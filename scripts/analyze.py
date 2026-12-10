"""Stage-3: profitability, scoring and classification. Pure computation on cached data (0 API calls).
All assumptions live in ASSUME and are written to data/assumptions.json."""
import sys, os, csv, json, re, collections, statistics, math
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C

ASSUME = dict(aftermarket_cap_note='If a new aftermarket substitute has >=50 lifetime units sold (Browse getItem estimatedSoldQuantity), realistic used OEM price is capped at max(1.5x that price, used p25).',
    fvf_rate=0.136, fvf_note="eBay US final value fee assumed 13.6% of total (item + shipping + sales tax). Verify current Parts & Accessories rate in Seller Hub.",
    per_order_fee=0.40, buyer_sales_tax=0.06, yard_sales_tax=0.06,
    overhead_per_part=2.50, overhead_note="$1 admission + ~25 mi round trip @ $0.70/mi ~ $18.50 per visit, spread over ~8 parts",
    process_minutes=20, process_note="clean 5 + photo 5 + list 5 + pack/ship 5 min per unit (excludes removal)",
    walk_minutes=5, sold_discount=0.85, sold_note="Realistic sale price = 85% of median ACTIVE asking price (sold data unavailable on this network). Conservative = min(p25, 70% of median). Optimistic = median.",
    return_reserve={"low": .03, "low-med": .05, "med": .08, "med-high": .12, "high": .18},
    ship_free=True, ship_note="Free shipping modeled (most competitors offer it). Label cost from USPS Ground Advantage commercial, avg zone ~5, Dec 2026 estimates; dimensional weight applied above 1 cu ft (divisor 166).",
)

def ship_cost(lb, box):
    L, W, H = [float(x) for x in box.split("x")]
    vol = L * W * H
    w = max(lb, vol / 166) if vol > 1728 else lb
    table = [(0.99, 6.25), (1, 8.75), (2, 10.25), (3, 11.75), (4, 12.75), (5, 13.75), (7, 16.5), (10, 20.0), (15, 26.0), (20, 31.0), (30, 40.0)]
    c = next((v for k, v in table if w <= k), 48.0)
    if max(L, W, H) > 22: c += 4.0  # USPS nonstandard length fee
    if max(L, W, H) > 30: c += 15.0
    return round(c, 2), round(w, 1)

def box_vol(box):
    """'16x12x6' -> cubic inches."""
    return math.prod(float(x) for x in box.split("x"))

def pack_cost(box):
    vol = box_vol(box)
    return 0.75 if vol <= 300 else 1.50 if vol <= 1200 else 3.50

price_list = {r["part_name"]: r for r in csv.DictReader(open("data/chesterfield_price_list.csv"))}
def yard_price(item):
    r = price_list.get(item); return float(r["price_usd"]) if r and r["price_usd"] not in ("", "WE DO NOT SELL") else None

sv = {r["keyword"]: int(r["us_monthly_search_volume"] or 0) for r in csv.DictReader(open("data/search_volume.csv"))} if os.path.exists("data/search_volume.csv") else {}

def fnum(x):
    try: return float(x)
    except Exception: return None

def econ(price, spec, yard):
    if price is None or yard is None: return None
    ship, dimw = ship_cost(spec["lb"], spec["box"]); pk = pack_cost(spec["box"])
    fees = ASSUME["fvf_rate"] * price * (1 + ASSUME["buyer_sales_tax"]) + ASSUME["per_order_fee"]
    rr = ASSUME["return_reserve"][spec["risk"]] * price
    cost = yard * (1 + ASSUME["yard_sales_tax"])
    net = price - fees - ship - pk - rr - ASSUME["overhead_per_part"] - cost
    A = price - fees - ship - pk - rr - ASSUME["overhead_per_part"]
    maxacq = min((A - 20) / (1 + ASSUME["yard_sales_tax"]), A / (2 * (1 + ASSUME["yard_sales_tax"])))
    be = (ship + pk + ASSUME["overhead_per_part"] + ASSUME["per_order_fee"] + cost) / (1 - ASSUME["fvf_rate"] * (1 + ASSUME["buyer_sales_tax"]) - ASSUME["return_reserve"][spec["risk"]])
    hrs = (spec["mins"] + ASSUME["process_minutes"] + ASSUME["walk_minutes"]) / 60
    cuft = box_vol(spec["box"]) / 1728
    return dict(price=round(price, 2), fees=round(fees, 2), ship=ship, dim_wt=dimw, pack=pk, return_reserve=round(rr, 2), yard_cost_taxed=round(cost, 2),
                net=round(net, 2), roi=round(net / (cost + ASSUME["overhead_per_part"]), 2), margin=round(net / price, 2),
                profit_per_hr=round(net / hrs, 2), profit_per_lb=round(net / max(spec["lb"], .25), 2), profit_per_cuft=round(net / cuft, 2),
                max_acq=round(max(0, maxacq), 2), breakeven_price=round(be, 2))

RISK5 = {"low": 5, "low-med": 4, "med": 3, "med-high": 1, "high": 0}

def score(row, spec, e):
    n = row["used_n"] or 0; sellers = row["used_sellers"] or 0; fresh = row["fresh30"] or 0
    # velocity PROXY (no sold data): breadth of sellers stocking it + share of listings < 30 days old
    dem = (row.get("am_best_sold") or 0) + 5 * (row.get("used_multi_qty_sold") or 0)
    vel = min(1, sellers / 25) * 10 + min(1, fresh / 0.4) * 7 + min(1, math.log10(1 + dem) / 3) * 8
    prof = max(0, min(25, (e["net"] / 40) * 25)) if e else 0
    # imbalance proxy: OEM premium over new aftermarket + limited supply depth
    prem = (row["used_median"] / row["am_median"]) if row["am_median"] and row["used_median"] else 1.5
    imb = min(1, max(0, (prem - 0.6) / 1.4)) * 12 + (8 if n < 40 else 5 if n < 100 else 2)
    simp = (15 if spec["mins"] <= 5 else 12 if spec["mins"] <= 8 else 9 if spec["mins"] <= 12 else 6 if spec["mins"] <= 15 else 3)
    if spec["prog"].lower().startswith(("required", "vin")): simp -= 5
    lb = spec["lb"]; shipsc = 10 if lb <= 1 else 8 if lb <= 2 else 6 if lb <= 4 else 3 if lb <= 8 else 1
    if box_vol(spec["box"]) > 1728: shipsc = min(shipsc, 2)
    ret = RISK5[spec["risk"]]
    parts = dict(s_velocity_proxy=round(vel, 1), s_profit=round(prof, 1), s_imbalance_proxy=round(imb, 1), s_simplicity=max(0, simp), s_shipping=shipsc, s_return=ret)
    parts["score"] = round(sum(parts.values()), 1)
    return parts

def classify(row, spec, e):
    if spec["prog"].lower().startswith(("required", "vin")) or spec["risk"] == "high":
        return "SKIP" if not e or e["net"] < 40 else "RESEARCH REQUIRED"
    if not e or (row["used_n"] or 0) < 5: return "RESEARCH REQUIRED"
    if e["net"] < 10: return "SKIP"
    if e["net"] >= 20 and e["roi"] >= 1.0 and (row["used_sellers"] or 0) >= 4:
        return "CONDITIONAL BUY"
    return "RESEARCH REQUIRED" if e["net"] >= 10 else "SKIP"

def confidence(row):
    n = row["used_n"] or 0
    if (row.get("used_multi_qty_sold") or 0) >= 5 and n >= 10: return "MEDIUM (active market + some used transaction counts)"
    if n >= 20 and (row["used_sellers"] or 0) >= 8: return "MEDIUM-LOW (active-market only; no sold data)"
    if n >= 5: return "LOW (thin active market; no sold data)"
    return "VERY LOW (insufficient listings)"

NONSUB = ["window","rain","acrylic","smoke","tint","organizer","guard","wrap","skin","pad","cushion","lid cover","armrest cover","cover only","sticker","decal",
          "deflector","led strip","seat cover","protector","mat","net","universal","pirate","skull","225/","235/","245/","265/"]
def probe_stats():
    P = collections.defaultdict(lambda: dict(am_sold=0, am_price=None, am_title=None, used_sold=0, used_probed=0, new_probed=0))
    if not os.path.exists("data/sold_quantity_probe.csv"): return P
    for r in csv.DictReader(open("data/sold_quantity_probe.csv")):
        d = P[r["cid"]]; sold = int(float(r["est_sold"] or 0))
        if r["cond_class"] == "USED":
            d["used_probed"] += 1; d["used_sold"] += sold
        else:
            d["new_probed"] += 1
            t = r["title"].lower()
            if any(w in t for w in NONSUB): continue
            if sold > d["am_sold"]: d.update(am_sold=sold, am_price=float(r["price"]), am_title=r["title"])
    return P

def main():
    PR = probe_stats()
    obs = list(csv.DictReader(open("data/active_market_observations.csv")))
    out = []
    for o in obs:
        spec = C.COMPONENTS[o["component"]]
        row = dict(cid=o["cid"], gen_id=o["gen_id"], make=o["make"], model=o["model"], years=o["years"], component=o["component"], component_name=spec["name"],
                   used_n=int(fnum(o["used_exact_n"]) or 0), used_sellers=int(fnum(o["used_sellers"]) or 0), used_p25=fnum(o["used_p25"]), used_median=fnum(o["used_median"]),
                   used_p75=fnum(o["used_p75"]), fresh30=fnum(o["used_share_listed_30d"]), med_age=fnum(o["used_med_age_days"]), free_ship=fnum(o["used_free_ship"]),
                   top_seller_share=fnum(o["used_top_seller_share"]), new_am_n=int(fnum(o.get("new_aftermarket_n")) or 0), am_median=fnum(o.get("new_am_median")),
                   am_min=fnum(o.get("new_am_min")), new_oem_n=int(fnum(o.get("new_oem_n")) or 0), new_oem_median=fnum(o.get("new_oem_median")))
        yard = yard_price(spec["yard_item"])
        med = row["used_median"]
        pr = PR[o["cid"]]
        row.update(am_best_sold=pr["am_sold"], am_best_price=pr["am_price"], am_best_title=pr["am_title"], used_multi_qty_sold=pr["used_sold"])
        cap = 1.5 * pr["am_price"] if pr["am_price"] and pr["am_sold"] >= 50 else None
        row["aftermarket_pressure"] = ("HIGH" if cap and med and cap < 0.85 * med else "MODERATE" if cap else "LOW/UNKNOWN")
        scen = {}
        if med:
            real = ASSUME["sold_discount"] * med
            if cap: real = min(real, max(cap, row["used_p25"] or 0))
            scen["cons"] = econ(min(row["used_p25"] or med, 0.7 * med, real), spec, yard)
            scen["real"] = econ(real, spec, yard)
            scen["opt"] = econ(med, spec, yard)
        e = scen.get("real")
        sc = score(row, spec, e)
        row.update(yard_item=spec["yard_item"], yard_price=yard, removal_min=spec["mins"], tools=spec["tools"], test=spec["test"], programming=spec["prog"],
                   return_risk=spec["risk"], pkg_lb=spec["lb"], box_in=spec["box"],
                   exp_sale_cons=scen.get("cons", {}) and scen["cons"]["price"], exp_sale_real=e and e["price"], exp_sale_opt=scen.get("opt", {}) and scen["opt"]["price"],
                   ship_est=e and e["ship"], fees_real=e and e["fees"], net_cons=scen.get("cons") and scen["cons"]["net"], net_real=e and e["net"], net_opt=scen.get("opt") and scen["opt"]["net"],
                   roi_real=e and e["roi"], margin_real=e and e["margin"], profit_per_hr=e and e["profit_per_hr"], profit_per_lb=e and e["profit_per_lb"],
                   profit_per_cuft=e and e["profit_per_cuft"], max_acq_price=e and e["max_acq"], breakeven_price=e and e["breakeven_price"],
                   **sc, confidence=confidence(row), classification=classify(row, spec, e), notes=spec["notes"])
        out.append(row)
    out.sort(key=lambda r: -r["score"])
    for i, r in enumerate(out, 1): r["rank"] = i
    keys = ["rank"] + [k for k in out[0] if k != "rank"]
    with open("data/opportunity_scores.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(out)
    json.dump(ASSUME, open("data/assumptions.json", "w"), indent=1)
    c = collections.Counter(r["classification"] for r in out)
    print(c)
    for r in out[:40]:
        print(f'{r["rank"]:3} {r["cid"][:40]:40} sc{r["score"]:5} n{r["used_n"]:4} s{r["used_sellers"]:3} med{r["used_median"]} net{r["net_real"]} roi{r["roi_real"]} am{r["am_median"]} {r["classification"]}')

if __name__ == "__main__":
    main()
