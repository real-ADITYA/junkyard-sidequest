"""CompsAPI sold-data pull (GET /v1/sold, 1 call per request, 10 requests/min) and parser.

Each query is a broad "model + part" search; returned sales are assigned to generations by their titles, so one call can
answer several candidates. A sale counts for a candidate only if its title passes the same strict checks as the
transaction evidence in evidence.py (model, at least one stated year inside the generation, part words).

Usage: python3 scripts/compsapi_run.py --plan          # show plan + live remaining quota (free /v1/usage call)
       python3 scripts/compsapi_run.py --run N         # make up to N uncached calls (never dips into RESERVE)
       python3 scripts/compsapi_run.py --parse         # cache -> data/compsapi_observations.csv + data/compsapi_sold_items.csv (0 calls)"""
import sys, os, csv, json, time, argparse, statistics, collections, datetime, urllib.parse, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import api, candidates as C, relevance as REL, taxonomy as T

RESERVE = 5
BASE = dict(days=90, size=240, condition="used", category="6030", stats="1")
# (query, candidate cids it answers). Ordered by evidence value: first-trip shortlist first, then the next-highest EVI.
QUERIES = [
    ("Charger radio", ["CHR-LD|nav_radio"]),
    ("CX-9 third brake light", ["MAZ-CX9-1|third_brake"]),
    ("Yaris cluster", ["TOY-YARIS-ECHO|cluster"]),
    ("MKS headlight", ["LIN-MKZ-MKS-MKX|headlight"]),
    ("Malibu headlight", ["GM-MALIBU-9|headlight", "GM-MALIBU-8|headlight", "GM-MALIBU-7|headlight"]),
    ("Econoline cup holder", ["FOR-ESERIES|cupholder"]),
    ("Corolla tail light", ["TOY-COROLLA-OLD|tail_light"]),
    ("Acura TL headlight", ["ACU-TL-4|headlight", "ACU-TL-3|headlight"]),
    ("Beetle glove box", ["VW-BEETLE-1|glove_box"]),
    ("Tacoma cluster", ["TOY-TACOMA-N140|cluster", "TOY-TACOMA-N200|cluster"]),
    ("Eclipse third brake light", ["MIT-ECLIPSE-4|third_brake"]),
    ("S10 cluster", ["GM-GMT325|cluster"]),
    ("Traverse amplifier", ["GM-LAMBDA|amp"]),
    ("ES350 headlight", ["LEX-ES-XV40|headlight"]),
    ("Sienna sliding door motor", ["TOY-SIENNA-XL30|slide_motor", "TOY-SIENNA-XL20|slide_motor"]),
    ("Prius display", ["TOY-PRIUS-XW20|mfd"]),
    ("Trailblazer brake light", ["GM-GMT360|third_brake"]),
    ("Pilot console lid", ["HON-PILOT-2|console_lid"]),
    ("Highlander control", ["TOY-HIGHLANDER-XU20|hvac_control"]),
    ("Charger console lid", ["CHR-LD|console_lid"]),
    ("F250 overhead console", ["FOR-SD-1|overhead_console"]),
    ("F250 cluster", ["FOR-SD-1|cluster"]),
    ("XC90 control", ["VOL-XC90-1|hvac_control"]),
    ("Grand Cherokee window switch", ["JEEP-WJ|master_switch", "JEEP-WK|master_switch", "JEEP-WK2|master_switch"]),
    ("Silverado window switch", ["GM-GMT800|master_switch", "GM-GMT900|master_switch"]),
    ("Civic ABS", ["HON-CIVIC-9|abs_mod"]),
    ("Azera headlight", ["HYU-AZERA-GENESIS|headlight"]),
    ("MDX headlight", ["ACU-MDX-2|headlight"]),
    ("TSX headlight", ["ACU-TSX|headlight"]),
    ("Grand Cherokee headlight", ["JEEP-WK2|headlight", "JEEP-WK|headlight"]),
    ("Elantra jack", ["HYU-ELANTRA-4|jack_kit"]),
    ("Silverado jack", ["GM-GMT900|jack_kit", "GM-GMT800|jack_kit"]),
    ("Tahoe console lid", ["GM-GMT900-SUV|console_lid", "GM-GMT800-SUV|console_lid"]),
    ("Silverado console lid", ["GM-GMT900|console_lid", "GM-GMT800|console_lid"]),
    ("Accord control", ["HON-ACCORD-7|hvac_control", "HON-ACCORD-8|hvac_control"]),
    ("Ram console lid", ["RAM-DR|console_lid", "RAM-BR|console_lid"]),
    ("Silverado cluster", ["GM-GMT800|cluster", "GM-GMT800-SUV|cluster"]),
    ("Sebring control", ["CHR-JR|hvac_control"]),
    # second wave (next-highest EVI with cars on the lot)
    ("CX-9 headlight", ["MAZ-CX9-1|headlight"]),
    ("Charger headlight", ["CHR-LD|headlight"]),
    ("Flex headlight", ["FOR-TAURUS-6|headlight"]),
    ("Journey amplifier", ["DOD-CALIBER-DART|amp"]),
    ("Compass radio", ["JEEP-MK|nav_radio"]),
    ("Sentra control", ["NIS-SENTRA-B15|hvac_control"]),
    ("328i headlight", ["BMW-E90|headlight"]),
    ("Highlander amplifier", ["TOY-HIGHLANDER-XU40|amp"]),
    ("Century console lid", ["GM-WBODY-OTHER|console_lid"]),
]
TX_MUST = {"master_switch": ("window",), "hvac_control": ("climate", "heater", "temperature", "a/c", " ac ", "hvac"),
           "abs_mod": ("abs",), "nav_radio": ("radio", "receiver", "uconnect", "navigation", "head unit", "display screen", "touchscreen"), "third_brake": ("brake", "stop"), "mfd": ("display", "screen", "monitor", "mfd")}
TX_EXCL = {"jack_kit": ("wheel", "rim", "donut", "t125", "t135", "tire w/", "tire and jack"), "third_brake": ("tail",),"overhead_console": ("lens",), "console_lid": ("cover only", "skin"), "cluster": ("bezel", "trim panel", "lens only"),
           "nav_radio": ("bezel", "trim", "usb", "hub", "switch", "vent", "panel", "knob", "antenna", "cluster", "harness", "faceplate", "control module", "amplifier", "speaker")}

NOT_YARD = ("rebuilt", "reprogrammed", "remanufactured", "reman ", "repair service", "mail in", "for parts", "aftermarket", "replacement for")

def url_for(q):
    return api.COMPS + "/v1/sold?" + urllib.parse.urlencode({"q": q, **BASE})
def cached(q):
    p = os.path.join(api.CACHE, "compsapi", hashlib.sha1(url_for(q).encode()).hexdigest()[:16] + ".json")
    return json.load(open(p))["data"] if os.path.exists(p) else None

def valid(cid, comp, title):
    gid = cid.split("|")[0]; g = T.BY_ID.get(gid); t = f" {title.lower()} "
    spec = C.COMPONENTS[comp]
    if not REL.relevant(gid, title): return False, "other model"
    if any(w in t for w in NOT_YARD) or t.strip().startswith("for "): return False, "rebuilt/replica (not a yard pull)"
    ys = REL.years_in(title)
    if not ys: return False, "no year in title"
    if g and not any(g["y0"] <= y <= g["y1"] for y in ys): return False, "years outside generation"
    if g and any(y < g["y0"] - 1 or y > g["y1"] + 1 for y in ys) and not any(g["y0"] <= y <= g["y1"] for y in ys): return False, "years outside generation"
    if any(m.lower() not in t for m in spec["must"]): return False, "part words"
    if any(x.lower() in t for x in spec["excl"]): return False, "excluded words"
    if comp in TX_MUST and not any(w in t for w in TX_MUST[comp]): return False, "part words"
    if any(w in t for w in TX_EXCL.get(comp, ())): return False, "excluded words"
    return True, ""

VARIANTS = {"hvac_control": [("digital/auto", ("digital", "automatic", "auto ")), ("manual", ("manual",))], "nav_radio": [("8.4in", ("8.4",)), ("4.3/5in", ("4.3", '5"', "5 in", "5.0"))], "headlight": [("HID/xenon", ("hid", "xenon")), ("LED", ("led",)), ("halogen", ("halogen",))]}
def variants(comp, got_t):
    out = []
    for name, keys in VARIANTS.get(comp, []):
        ps = [p for t, p in got_t if any(k in t.lower() for k in keys)]
        if ps: out.append(f"{name}: {len(ps)} sold, median ${statistics.median(ps):.0f}")
    return ("; " + "; ".join(out)) if out else ""

def wmedian(pairs):
    """Median of unit prices weighted by units sold."""
    xs = sorted(pairs); tot = sum(u for _, u in xs); acc = 0
    for p, u in xs:
        acc += u
        if acc >= tot / 2: return p
    return None

def yard_years():
    yy = collections.defaultdict(set)
    for v in csv.DictReader(open("data/junkyard_inventory.csv")):
        if str(v["year"]).isdigit(): yy[T.gen_id(v)].add(int(v["year"]))
    return yy
def span(title):
    ys = REL.years_in(title); return set(range(min(ys), max(ys) + 1)) if ys else set()

def parse():
    S = {r["cid"]: r for r in csv.DictReader(open("data/opportunity_scores.csv"))}
    YY = yard_years()
    obs, items = [], []
    for q, cids in QUERIES:
        d = cached(q)
        if d is None: continue
        its = d.get("items") or []
        trunc = bool(d.get("next_page"))
        st = d.get("stats") or {}
        # A full page holds only the newest 240 sales: rate must use the span those sales actually cover, not 90 days.
        win = BASE["days"]
        if trunc and st.get("oldest_sale") and st.get("newest_sale"):
            a_, b_ = (datetime.datetime.fromisoformat(st[k].replace("Z", "+00:00")) for k in ("oldest_sale", "newest_sale"))
            win = max(1, round((b_ - a_).total_seconds() / 86400, 1))
        for cid in cids:
            if cid not in S: continue
            comp = S[cid]["component"]; got = []; got_t = []
            for it in its:
                ok, why = valid(cid, comp, it.get("title", ""))
                unit = (it.get("price") or 0) + (it.get("shipping_cost") or 0)   # what the buyer paid per unit, delivered
                items.append(dict(query=q, cid=cid, kept=ok, reason=why, item_id=it.get("item_id"), title=it.get("title"), last_sold=it.get("last_sold"),
                                  units_sold=it.get("units_sold"), price=it.get("price"), shipping_cost=it.get("shipping_cost"), delivered_price=round(unit, 2),
                                  format=it.get("format"), url=it.get("url"), image=it.get("image")))
                yardy = ok and bool(span(it.get("title", "")) & YY.get(cid.split("|")[0], set()))
                items[-1]["matches_yard_years"] = yardy
                if ok: got.append((round(unit, 2), int(it.get("units_sold") or 1), yardy)); got_t.append((it.get("title", ""), round(unit, 2)))
            # units_sold on a multi-quantity listing can be its lifetime total, so the velocity used for decisions counts
            # listings with a sale in the window (a floor); the unit total is kept in notes as a ceiling.
            # Prefer sales whose title years overlap the model years actually on the lot (falls back to the whole generation).
            gy = [x for x in got if x[2]]; scope = "yard model years" if len(gy) >= 6 else "whole generation"
            use = gy if len(gy) >= 6 else got
            units = sum(u for _, u, _ in use); n = len(use); ps = [p for p, _, _ in use]
            obs.append(dict(date=datetime.date.today().isoformat(), cid=cid, source="compsapi", window_days=win, units_sold=n,
                            avg_sold_price=round(sum(ps) / n, 2) if n else "",
                            median_sold_price=round(statistics.median(ps), 2) if n else "", sell_through_pct="", active_listings=S[cid]["used_n"], sellers="",
                            notes=f"q='{q}'; {n} sold listings (up to {units} units), scope {scope} ({len(gy)} of {len(got)} generation sales match yard years); {len(its)} returned" + (f"; page full: newest 240 sales span {win} days" if trunc else "") + variants(comp, got_t)))
    with open("data/compsapi_observations.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(obs[0].keys())); w.writeheader(); w.writerows(obs)
    with open("data/compsapi_sold_items.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(items[0].keys())); w.writeheader(); w.writerows(items)
    print(f"parsed {len(obs)} candidate observations from {sum(1 for q,_ in QUERIES if cached(q) is not None)} cached queries; {sum(i['kept'] for i in items)} sales kept of {len(items)} item-candidate pairs")

def used_estimate(remote_used):
    """/v1/usage lags by minutes, so a second --run right after the first would see a stale count and spend the reserve.
    For each earlier usage reading this month, add the paid calls logged after it; trust the highest of those and the live number."""
    month = datetime.date.today().strftime("%Y-%m"); best = remote_used; readings = []
    rows = []
    if os.path.exists(api.LOG):
        with open(api.LOG) as fh: rows = list(csv.DictReader(fh))
    for r in rows:
        if r["api"] != "compsapi" or not r["timestamp"].startswith(month): continue
        if r["endpoint"] == "v1/usage" and "used=" in r["note"] and r["note"].split("used=")[1].isdigit(): readings.append(int(r["note"].split("used=")[1]))
        elif r["endpoint"] == "v1/sold" and r["from_cache"] == "False": readings = [x + 1 for x in readings]
        best = max([best] + readings)
    return best

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--plan", action="store_true"); ap.add_argument("--run", type=int, default=0); ap.add_argument("--parse", action="store_true")
    a = ap.parse_args()
    if a.plan or a.run:
        st, u = api.comps_usage()
        left = (u.get("monthly_quota", 0) - used_estimate(u.get("monthly_used", 0))) if st == 200 else 0
        todo = [(q, c) for q, c in QUERIES if cached(q) is None]
        print(f"plan: {len(QUERIES)} queries ({len(todo)} uncached) covering {sum(len(c) for _, c in QUERIES)} candidates; quota left {left}, reserve {RESERVE}")
        if a.run:
            n = min(a.run, len(todo), left - RESERVE)
            if n <= 0: sys.exit("no calls allowed (quota minus reserve)")
            for q, _ in todo[:n]:
                try:
                    d = api.comps_search(q, **BASE); print(f"{q:32} count={d.get('count')} next={d.get('next_page')} median={((d.get('stats') or {}).get('median'))}")
                except Exception as e: print(q, "ERROR", str(e)[:200])
                time.sleep(6.5)   # 10 requests/minute
    if a.parse: parse()
