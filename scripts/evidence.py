"""Evidence layer: ranks every scored candidate by the value of buying sold-data evidence for it, plans the CompsAPI
budget, writes the manual Terapeak search list, folds in whatever sold data exists, and builds the first-trip shortlist.
0 API calls. Rule: nothing is BUY without sold evidence (manual Terapeak rows or CompsAPI rows) that passes BUY_RULE.

Inputs : data/opportunity_scores.csv, data/sold_quantity_probe.csv, data/manual_sold_observations.csv,
         data/compsapi_observations.csv (written by compsapi_run.py --parse), data/junkyard_inventory.csv,
         data/interchangeability.csv, data/oem_part_numbers.csv
Outputs: data/evidence_priority.csv, data/compsapi_plan.csv, reports/terapeak_search_list.csv,
         data/transaction_signals.csv, data/first_trip_shortlist.csv, data/evidence_summary.json"""
import sys, os, csv, json, math, re, collections, statistics
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C, taxonomy as T
from compsapi_run import RESERVE
from analyze import econ, ASSUME

COMPS_BUDGET = 100          # CompsAPI calls per month on this plan (1 call per sold search); RESERVE lives in compsapi_run.py
BUY_RULE = dict(min_units_90d=6, min_net=25.0, min_roi=1.0, max_months_supply=6.0)
SHORTLIST_N = 25

f = lambda x: float(x) if x not in (None, "", "None") else None
S = list(csv.DictReader(open("data/opportunity_scores.csv")))

# ---- yard units per candidate (current inventory) ----
inv = list(csv.DictReader(open("data/junkyard_inventory.csv")))
gen_units = collections.Counter(T.gen_id(v) for v in inv)
part_rows = list(csv.DictReader(open("data/yard_shopping_list_by_part.csv")))
cid_units = collections.Counter(); seen = set()
for r in part_rows:
    if (r["cid"], r["vin"]) not in seen: seen.add((r["cid"], r["vin"])); cid_units[r["cid"]] += 1
def yard_n(s): return max(gen_units.get(s["gen_id"], 0), cid_units.get(s["cid"], 0))

# ---- transaction evidence already in hand: getItem estimatedSoldQuantity (lifetime, multi-qty listings only) ----
# A used listing counts as evidence only if its title is this part on this generation: relevance filter, at least one
# stated year inside the generation (no +/-1 slack), and a part-word check (a seat switch is not a window switch).
import relevance as REL, datetime
NEVER = {"clockspring"}   # field-guide rule: airbag-circuit parts are never pulled for resale
TX_MUST = {"master_switch": ("window",), "fourwd_switch": ("4wd", "4x4", "4 wd", "transfer", "4-wheel", "4 wheel")}
TX_EXCL = {"overhead_console": ("lens",), "console_lid": ("cover only", "skin")}
TODAY = datetime.date(2026, 12, 7)
def tx_valid(r, comp):
    t = r["title"].lower(); g = T.BY_ID.get(r["cid"].split("|")[0])
    if not REL.relevant(r["cid"].split("|")[0], r["title"]): return False
    if g:
        ys = REL.years_in(r["title"])
        if ys and not any(g["y0"] <= y <= g["y1"] for y in ys): return False
    if comp in TX_MUST and not any(w in t for w in TX_MUST[comp]): return False
    if any(w in t for w in TX_EXCL.get(comp, ())): return False
    return True
probe = collections.defaultdict(lambda: dict(used_sold=0, used_listings=0, new_sold=0, new_listings=0, used_rate=0.0, used_rev=0.0, used_sellers=set(), rejected=0))
TXL = []
for r in csv.DictReader(open("data/sold_quantity_probe.csv")):
    d = probe[r["cid"]]; sold = int(float(r["est_sold"] or 0)); comp = r["cid"].split("|")[-1] if "|" in r["cid"] else None
    comp = next((s["component"] for s in S if s["cid"] == r["cid"]), comp)
    if r["cond_class"] == "USED":
        d["used_listings"] += 1
        if sold and not tx_valid(r, comp): d["rejected"] += sold; continue
        months = max(1.0, (TODAY - datetime.date.fromisoformat(r["created"])).days / 30.4) if r["created"] else 12.0
        d["used_sold"] += sold; d["used_rate"] += sold / months; d["used_rev"] += sold * float(r["price"])
        if sold: d["used_sellers"].add(r["seller"]); TXL.append(dict(cid=r["cid"], cond="USED", units=sold, per_month=round(sold / months, 2), price=r["price"], seller=r["seller"], created=r["created"], title=r["title"]))
    else:
        d["new_listings"] += 1; d["new_sold"] += sold
        if sold: TXL.append(dict(cid=r["cid"], cond="NEW", units=sold, per_month=round(sold / (max(1.0, (TODAY - datetime.date.fromisoformat(r["created"])).days / 30.4) if r["created"] else 12.0), 2), price=r["price"], seller=r["seller"], created=r["created"], title=r["title"]))

def tx_metrics(s, pr):
    """Units actually sold on used multi-quantity listings: a lower bound on market velocity at a known price."""
    if not pr["used_sold"]: return {}
    price = pr["used_rev"] / pr["used_sold"]; yp = yard_price_of(s)
    e = econ(price, spec_of(s), yp) if yp is not None else None
    ok = pr["used_rate"] * 3 >= BUY_RULE["min_units_90d"] and e and e["net"] >= BUY_RULE["min_net"] and e["roi"] >= BUY_RULE["min_roi"]
    return dict(tx_units=pr["used_sold"], tx_per_month=round(pr["used_rate"], 2), tx_avg_price=round(price, 2), tx_sellers=len(pr["used_sellers"]),
                tx_net=e and e["net"], tx_pass=bool(ok))

# ---- sold observations (manual Terapeak + parsed CompsAPI) ----
def load_obs(path):
    return list(csv.DictReader(open(path))) if os.path.exists(path) else []
OBS = collections.defaultdict(list)
for r in load_obs("data/manual_sold_observations.csv") + load_obs("data/compsapi_observations.csv"):
    if r.get("cid") and f(r.get("units_sold")) is not None: OBS[r["cid"]].append(r)

# ---- part numbers ----
pn = {r["cid"]: r["top_part_numbers_by_title_frequency"] for r in csv.DictReader(open("data/oem_part_numbers.csv"))}
inter = collections.defaultdict(list)
for r in csv.DictReader(open("data/interchangeability.csv")):
    for g in r["gen_ids"].split("|"): inter[(g, r["component"])].append(r)

# Spoiler-mounted third brake lights sell as the whole liftgate spoiler: oversize box, longer removal, priced as SPOILER/AIR DAM.
SPOILER_CHMSL = {"MAZ-CX9-1|third_brake", "MIT-ECLIPSE-4|third_brake", "GM-GMT360|third_brake"}
YARD_SPOILER = 19.0
def spec_of(s):
    sp = C.COMPONENTS[s["component"]]
    if s.get("cid") in SPOILER_CHMSL: sp = dict(sp, box="50x16x10", lb=12.0, mins=25, risk="med", yard_item="SPOILER/AIR DAM")
    return sp
def yard_price_of(s): return YARD_SPOILER if s.get("cid") in SPOILER_CHMSL else f(s["yard_price"])

def min_sold_price(s):
    """Lowest sold median at which BUY_RULE's profit tests pass (same fee/ship/yard model as analyze.py)."""
    spec = spec_of(s); yp = yard_price_of(s)
    if yp is None: return None
    for p in range(5, 2000):
        e = econ(float(p), spec, yp)
        if e["net"] >= BUY_RULE["min_net"] and e["roi"] >= BUY_RULE["min_roi"]: return float(p)
    return None

YARD_MODEL = collections.defaultdict(collections.Counter)
for v in inv: YARD_MODEL[T.gen_id(v)][v["model"]] += 1
PART_Q = {"third_brake": "third brake light", "cluster": "cluster", "headlight": "headlight", "tail_light": "tail light", "amp": "amplifier",
          "slide_motor": "sliding door motor", "mfd": "display", "nav_radio": "radio", "hvac_control": "climate control", "master_switch": "window switch",
          "jack_kit": "jack", "console_lid": "console lid", "abs_mod": "ABS"}
def keywords(s):
    """Search phrase for sold searches: dominant yard model + short part phrase (eBay/Terapeak match every word; years go in their own column)."""
    gid = s["gen_id"]
    mdl = YARD_MODEL[gid].most_common(1)[0][0] if YARD_MODEL.get(gid) else s["model"].split("/")[0]
    mdl = re.sub(r"\s*(Pickup|Pick-Up|Van)$", "", mdl)
    if len(mdl) <= 2: mdl = s["model"].split("/")[0]   # "ES" -> "ES350"
    q = C.COMPONENTS[s["component"]]["q"]; q = q[0] if isinstance(q, list) else q
    part = PART_Q.get(s["component"], re.sub(r"\b(oem|assembly)\b", "", q).strip())
    return f"{mdl} {part}".replace("  ", " ")

def evi(s, yn, pr):
    """Value of sold evidence: how much profit the decision could unlock x how uncertain it is now."""
    spec = spec_of(s); nr, no = f(s["net_real"]) or 0, f(s["net_opt"]) or 0
    if no <= 5: return 0.0                                  # even at full asking price it loses: sold data can't rescue it
    upside = 0.5 * max(nr, 0) + 0.5 * max(no, 0)
    avail = 0.2 + 0.8 * min(yn, 4) / 4                      # can the first trip actually buy it
    depth = max(0.2, min(int(s["used_n"] or 0), 25) / 25)   # does a used market exist at all
    dem = (int(float(s["am_best_sold"] or 0))) + 5 * pr["used_sold"]
    demand = 1 + 0.5 * min(1, math.log10(1 + dem) / 3)     # buyers demonstrably purchase this part for this vehicle
    unc = 0.1 if OBS.get(s["cid"]) else 0.7 if pr["used_sold"] >= 3 else 1.0
    prac = 0.3 if spec["prog"].lower().startswith(("required", "vin")) or spec["risk"] == "high" else 1.0
    return round(upside * avail * depth * demand * unc * prac, 2)

def sold_metrics(s, obs):
    """Aggregate sold observations -> velocity, median sold, supply/demand, profit at sold price, verdict."""
    best = max(obs, key=lambda r: (f(r.get("window_days")) or 0, f(r.get("units_sold")) or 0))
    w = f(best.get("window_days")) or 90; units = f(best["units_sold"]) or 0
    units90 = units * 90 / w; per_mo = units * 30 / w
    med = f(best.get("median_sold_price")) or f(best.get("avg_sold_price"))
    active = f(best.get("active_listings")) or f(s["used_n"]) or 0
    months = active / per_mo if per_mo else None
    st = f(best.get("sell_through_pct"))
    if st is None and units + active: st = round(100 * units / (units + active), 1)
    e = econ(med, spec_of(s), yard_price_of(s)) if med and yard_price_of(s) is not None else None
    ok = (units90 >= BUY_RULE["min_units_90d"] and e and e["net"] >= BUY_RULE["min_net"] and e["roi"] >= BUY_RULE["min_roi"]
          and (months is None or months <= BUY_RULE["max_months_supply"]))
    why = [] if ok else [m for m, c in [(f"only {units90:.0f} sold/90d", units90 < BUY_RULE["min_units_90d"]),
                                         (f"net at sold median ${e['net'] if e else 0:.0f}", not e or e["net"] < BUY_RULE["min_net"]),
                                         (f"ROI {e['roi'] if e else 0:.2f} < {BUY_RULE['min_roi']}", bool(e) and e["net"] >= BUY_RULE["min_net"] and e["roi"] < BUY_RULE["min_roi"]),
                                         (f"{months:.1f} months of supply" if months else "", months is not None and months > BUY_RULE["max_months_supply"])] if c]
    return dict(sold_source=best.get("source"), sold_window_days=w, sold_units_90d=round(units90, 1), sold_per_month=round(per_mo, 2),
                sold_median=med, sell_through_pct=st, active_listings=active, months_of_supply=months and round(months, 1),
                net_at_sold=e and e["net"], roi_at_sold=e and e["roi"], max_pay_at_sold=e and e["max_acq"],
                evidence_verdict="BUY" if ok else "PASS (sold data)",
                verdict_reason=(f"{units90:.0f} sold listings/90d at median ${med:.0f} delivered; {months or 0:.1f} months of supply; net ${e['net']:.0f}, ROI {e['roi']:.1f}" if ok else "; ".join(why)))

rows = []
for s in S:
    yn = yard_n(s); pr = probe[s["cid"]]
    r = dict(cid=s["cid"], gen_id=s["gen_id"], make=s["make"], model=s["model"], years=s["years"], component=s["component"],
             component_name=s["component_name"], classification_ask=s["classification"], yard_units=yn,
             used_n=s["used_n"], used_sellers=s["used_sellers"], used_median_ask=s["used_median"], net_real_ask=s["net_real"], net_opt_ask=s["net_opt"],
             yard_price=s["yard_price"], probe_used_units_sold=pr["used_sold"], probe_used_listings=pr["used_listings"],
             probe_new_units_sold=pr["new_sold"], am_best_sold=s["am_best_sold"], evi=evi(s, yn, pr),
             min_sold_median_for_buy=min_sold_price(s), keywords=keywords(s), part_numbers=pn.get(s["cid"], ""))
    tx = tx_metrics(s, pr); r.update(tx_units=tx.get("tx_units", 0), tx_per_month=tx.get("tx_per_month", ""), tx_avg_price=tx.get("tx_avg_price", ""),
                                     tx_sellers=tx.get("tx_sellers", ""), tx_net=tx.get("tx_net", ""))
    if OBS.get(s["cid"]): r.update(sold_metrics(s, OBS[s["cid"]]))
    elif tx.get("tx_pass"):
        r.update(evidence_verdict="BUY", verdict_reason=f"transactions: {tx['tx_units']} used units sold at ~${tx['tx_avg_price']:.0f} ({tx['tx_per_month']}/mo, {tx['tx_sellers']} seller(s)); net ${tx['tx_net']:.0f}")
    elif tx:
        r.update(evidence_verdict="TRANSACTIONS BELOW BUY BAR", verdict_reason=f"{tx['tx_units']} used units sold at ~${tx['tx_avg_price']:.0f} ({tx['tx_per_month']}/mo); net at that price ${tx['tx_net'] or 0:.0f}")
    else:
        r.update(evidence_verdict="NO SOLD DATA", verdict_reason="asking prices only")
    rows.append(r)
# your own sales override the market model (scripts/ledger.py -> data/my_results_by_part.csv)
OWN = {r["cid"]: r for r in csv.DictReader(open("data/my_results_by_part.csv"))} if os.path.exists("data/my_results_by_part.csv") else {}
for r in rows:
    o = OWN.get(r["cid"])
    if not o: continue
    r.update(own_sold=o["sold"], own_net_median=o["realized_net_median"], own_days_to_sell=o["days_to_sell_median"], own_verdict=o["own_verdict"])
    if o["own_verdict"] == "PASS (own sales)":
        r.update(evidence_verdict="PASS (own sales)", verdict_reason=f"your {o['sold']} sales netted a median ${o['realized_net_median']}")
    elif o["own_verdict"] == "PASS (unsold)":
        r.update(evidence_verdict="PASS (own sales)", verdict_reason="your copy sat listed over 60 days without selling")
    elif o["sold"] not in ("", "0"):
        r["verdict_reason"] += f" · your sales: {o['sold']} sold, median net ${o['realized_net_median']}, {o['days_to_sell_median']} days"
rows.sort(key=lambda r: -r["evi"])
for i, r in enumerate(rows, 1): r["evi_rank"] = i
cols = ["evi_rank"] + list(dict.fromkeys(k for r in rows for k in r if k != "evi_rank"))
for r in rows:
    for k in cols: r.setdefault(k, "")
with open("data/evidence_priority.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)

# ---- next CompsAPI targets (after the monthly reset): highest EVI still without sold data ----
todo = [r for r in rows if r["evi"] > 0 and r["evidence_verdict"] in ("NO SOLD DATA", "TRANSACTIONS BELOW BUY BAR") and r["component"] not in NEVER]
plan = todo[:COMPS_BUDGET - RESERVE]
with open("data/compsapi_next_plan.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["priority", "cid", "gen_id", "suggested_query", "evi", "yard_units", "min_sold_median_for_buy"])
    for i, r in enumerate(plan, 1): w.writerow([i, r["cid"], r["gen_id"], r["keywords"], r["evi"], r["yard_units"], r["min_sold_median_for_buy"]])

# ---- manual Terapeak list: same order; record into manual_sold_observations.csv ----
with open("reports/terapeak_search_list.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["priority", "cid", "terapeak_keywords", "years_to_match", "filters", "buy_if", "what_to_record"])
    for i, r in enumerate(todo[:90], 1):
        w.writerow([i, r["cid"], r["keywords"], r["years"], "Sold tab · Last 90 days · Condition: Used · Category: eBay Motors > Parts & Accessories · skim titles, exclude other models / 'for parts'",
                    f"≥{BUY_RULE['min_units_90d']} sold in 90 days AND avg sold ≥ ${r['min_sold_median_for_buy']:.0f} AND ≤{BUY_RULE['max_months_supply']:.0f} months of supply" if r["min_sold_median_for_buy"] else "",
                    "Total sold, Avg sold price, Sell-through %, Total sellers, active listings → one row in data/manual_sold_observations.csv (source=terapeak, window_days=90)"])

# ---- transaction signals: units actually sold, by component (getItem lifetime counts on multi-qty listings) ----
comp = collections.defaultdict(lambda: dict(used_units=0, new_units=0, used_listings=0, new_listings=0, candidates=0, ask_buys=0, shortlisted=0))
for s in S:
    pr = probe.get(s["cid"])
    d = comp[s["component"]]; d["candidates"] += 1; d["ask_buys"] += s["classification"] == "CONDITIONAL BUY"
    if pr: d["used_units"] += pr["used_sold"]; d["new_units"] += pr["new_sold"]; d["used_listings"] += pr["used_listings"]; d["new_listings"] += pr["new_listings"]

# ---- donor models backed by sold titles (a generation can group models whose parts differ, e.g. Azera vs Genesis) ----
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
SOLD_T = collections.defaultdict(list)
if os.path.exists("data/compsapi_sold_items.csv"):
    for r in csv.DictReader(open("data/compsapi_sold_items.csv")):
        if r["kept"] == "True": SOLD_T[r["cid"]].append(norm(r["title"]))
def donor_models(cid):
    gid = cid.split("|")[0]; ts = SOLD_T.get(cid, [])
    models = list(YARD_MODEL.get(gid, {}))
    if not ts: return set(models)
    keep = set()
    for m in models:
        k = norm(re.sub(r"\s*(Pickup|Pick-Up|Van)$", "", m))
        n = sum(1 for t in ts if k and k in t)
        if n >= 3 or (ts and n / len(ts) >= 0.1): keep.add(m)
    return keep
def matched_donors(cid):
    gid = cid.split("|")[0]; ms = donor_models(cid)
    return [v for v in inv if T.gen_id(v) == gid and v["model"] in ms]

# ---- first-trip shortlist ----
def tx_strong(r):   # several units sold, steadily, at a price that still pays
    return int(r["tx_units"] or 0) >= 3 and (f(r["tx_per_month"]) or 0) >= 0.5 and (f(r["tx_net"]) or 0) >= 15
def eligible(r):
    spec = C.COMPONENTS[r["component"]]
    return (r["evidence_verdict"] == "BUY" and r["component"] not in NEVER and len(matched_donors(r["cid"])) >= 1
            and not spec["prog"].lower().startswith(("required", "vin")) and spec["risk"] != "high")
excluded_buys = [r for r in rows if r["evidence_verdict"] == "BUY" and not eligible(r)]
# Rank by profit per unit at the sold median, lightly weighted by how fast it sells.
short = sorted([r for r in rows if eligible(r)], key=lambda r: -((f(r.get("net_at_sold")) or f(r.get("tx_net")) or 0) * min(1, (f(r.get("sold_units_90d")) or 6) / 30) ** 0.25))[:30]
for r in short: comp[r["component"]]["shortlisted"] += 1
with open("data/transaction_signals.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["component", "component_name", "used_units_sold_lifetime", "used_listings_probed", "new_units_sold_lifetime", "new_listings_probed",
                                    "new_units_per_listing", "candidates", "ask_side_conditional_buys", "shortlisted"])
    for k, d in sorted(comp.items(), key=lambda kv: -(kv[1]["new_units"] + 5 * kv[1]["used_units"])):
        w.writerow([k, C.COMPONENTS[k]["name"], d["used_units"], d["used_listings"], d["new_units"], d["new_listings"],
                    round(d["new_units"] / d["new_listings"], 1) if d["new_listings"] else "", d["candidates"], d["ask_buys"], d["shortlisted"]])

with open("data/transaction_listings.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["cid", "cond", "units", "per_month", "price", "seller", "created", "title"]); w.writeheader()
    w.writerows(sorted(TXL, key=lambda x: -x["units"]))
with open("data/first_trip_shortlist.csv", "w", newline="") as fh:
    keys = ["rank", "cid", "make", "model", "years", "component_name", "yard_units", "donor_models", "donors", "yard_price", "sold_listings_90d", "sold_median_delivered", "sold_window_days",
            "months_of_supply", "net_at_sold", "roi_at_sold", "used_median_ask", "active_listings", "evidence", "part_numbers", "fitment_notes", "variant_notes", "check_search"]
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader()
    for i, r in enumerate(short, 1):
        shared = sorted({g for x in inter.get((r["gen_id"], r["component"]), []) for g in x["gen_ids"].split("|")} - {r["gen_id"]})
        note = next((o.get("notes", "") for o in OBS.get(r["cid"], [])), "")
        md = matched_donors(r["cid"])
        w.writerow(dict(rank=i, cid=r["cid"], make=r["make"], model=r["model"], years=r["years"], component_name=r["component_name"], yard_units=len(md),
                        donor_models="/".join(sorted(donor_models(r["cid"]))), donors=" | ".join(f'{v["store"]} {v["row"]}: {v["year"]} {v["model"]} {v["color"].title()}' for v in md),
                        yard_price=r["yard_price"], sold_listings_90d=r.get("sold_units_90d", ""), sold_median_delivered=r.get("sold_median", ""),
                        sold_window_days=r.get("sold_window_days", ""), months_of_supply=r.get("months_of_supply", ""), net_at_sold=r.get("net_at_sold") or r.get("tx_net"),
                        roi_at_sold=r.get("roi_at_sold", ""), used_median_ask=r["used_median_ask"], active_listings=r.get("active_listings", r["used_n"]),
                        evidence=r["verdict_reason"], part_numbers=r["part_numbers"], fitment_notes=("part # also seen on: " + ", ".join(shared[:8])) if shared else "",
                        variant_notes="; ".join(x for x in note.split("; ") if "sold, median" in x), check_search=r["keywords"]))

summ = dict(candidates=len(rows), with_sold_data=sum(1 for r in rows if OBS.get(r["cid"])),
            buy=sum(1 for r in rows if r["evidence_verdict"] == "BUY"), tx_below_bar=sum(1 for r in rows if r["evidence_verdict"] == "TRANSACTIONS BELOW BUY BAR"),
            tx_units_rejected=sum(d["rejected"] for d in probe.values()), pass_sold=sum(1 for r in rows if r["evidence_verdict"] == "PASS (sold data)"),
            evi_positive=sum(1 for r in rows if r["evi"] > 0), next_plan=len(plan), shortlist=len(short), excluded_buys=[r["cid"] for r in excluded_buys], buy_rule=BUY_RULE,
            evidenced_evi_share=round(sum(r["evi"] for r in rows if OBS.get(r["cid"])) / max(1, sum(r["evi"] for r in rows)), 3),
            sold_vs_ask_median_ratio=round(statistics.median([f(r["sold_median"]) / f(r["used_median_ask"]) for r in rows if OBS.get(r["cid"]) and f(r.get("sold_median")) and f(r["used_median_ask"])] or [0]), 3),
            ask_conditional_buys_tested=sum(1 for r in rows if OBS.get(r["cid"]) and r["classification_ask"] == "CONDITIONAL BUY"),
            ask_conditional_buys_confirmed=sum(1 for r in rows if OBS.get(r["cid"]) and r["classification_ask"] == "CONDITIONAL BUY" and r["evidence_verdict"] == "BUY"))
json.dump(summ, open("data/evidence_summary.json", "w"), indent=1)
print(json.dumps(summ))
