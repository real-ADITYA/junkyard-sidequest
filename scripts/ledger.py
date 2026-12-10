"""Your own sales -> realized profit, days to sell, returns, and model calibration. 0 API calls.
Input:  data/my_ledger.csv (one row per part; fill it in as you buy, list, sell; see reports/first_trip_plan.md)
Output: data/my_results_by_part.csv (read by evidence.py), data/my_calibration.json, printed summary.
Usage:  python3 scripts/ledger.py"""
import csv, os, json, datetime, statistics, collections, sys
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))   # analyze reads data/ on import
from analyze import ASSUME, ship_cost

LEDGER = "data/my_ledger.csv"
UNSOLD_DAYS = 60   # listed this long with no sale -> the part is demoted in evidence.py

def f(x):
    try: return float(str(x).replace("$", "").replace(",", ""))
    except Exception: return None
def d(x):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try: return datetime.datetime.strptime(x.strip(), fmt).date()
        except Exception: pass
    return None

def settle(r, today):
    """One bought ledger row -> money and timing. Returns None for rows not bought yet."""
    st = r["status"].strip().lower()
    if st in ("planned", "add-on", "skipped", ""): return None
    cost = (f(r["yard_price_paid"]) or 0) + (f(r["tax_paid"]) or 0) + (f(r["admission_share"]) or 0)
    sale = (f(r["sale_price"]) or 0) + (f(r["shipping_charged"]) or 0)
    exp = sum(f(r[k]) or 0 for k in ("label_cost", "ebay_fees", "promoted_fee", "supplies_cost"))
    refund = f(r["refund_amount"]) or 0
    sold = st in ("sold", "returned", "relisted") and sale > 0
    ld, sd = d(r["list_date"]), d(r["sold_date"])
    box_ok = f(r["packed_lb_actual"]) and r["box_actual"].count("x") == 2
    return dict(r, cost=round(cost, 2), gross=round(sale, 2), expenses=round(exp, 2), sold=sold,
                realized_net=round(sale - exp - refund - cost, 2) if sold else "", open_cost=round(cost + exp, 2) if not sold else "",
                is_return=r["returned"].strip().upper().startswith("Y"),
                days_to_sell=(sd - ld).days if sd and ld else "", days_listed=(today - ld).days if ld and not sd else "",
                fee_rate=round(f(r["ebay_fees"]) / sale, 4) if sold and f(r["ebay_fees"]) else "",
                label_vs_model=round(f(r["label_cost"]) - ship_cost(f(r["packed_lb_actual"]), r["box_actual"])[0], 2) if sold and f(r["label_cost"]) and box_ok else "")

def verdict(L):
    """Your results for one part: PASS once two sales net a median under $10, or when nothing sold after UNSOLD_DAYS listed."""
    nets = [o["realized_net"] for o in L if o["sold"]]
    if len(nets) >= 2: return "PASS (own sales)" if statistics.median(nets) < 10 else "CONFIRMED (own sales)" if statistics.median(nets) >= 15 else ""
    if not nets and any(o["days_listed"] != "" and o["days_listed"] > UNSOLD_DAYS for o in L): return "PASS (unsold)"
    return ""

def main():
    if not os.path.exists(LEDGER): print("no data/my_ledger.csv yet: run scripts/trip_plan.py"); return
    ops = {r["cid"]: r for r in csv.DictReader(open("data/operational_audit.csv"))} if os.path.exists("data/operational_audit.csv") else {}
    today = datetime.date.today()
    out = [o for o in (settle(r, today) for r in csv.DictReader(open(LEDGER))) if o]
    by = collections.defaultdict(list)
    for o in out: by[o["cid"]].append(o)
    res = []
    for cid, L in by.items():
        s = [o for o in L if o["sold"]]; nets = [o["realized_net"] for o in s]
        dts = [o["days_to_sell"] for o in s if o["days_to_sell"] != ""]
        op = ops.get(cid, {})
        res.append(dict(cid=cid, part=L[0]["part"], bought=len(L), sold=len(s), returns=sum(o["is_return"] for o in L),
                        unsold_listed=sum(1 for o in L if not o["sold"] and o["status"].lower() == "listed"),
                        realized_net_total=round(sum(nets), 2), realized_net_median=round(statistics.median(nets), 2) if nets else "",
                        sale_price_median=round(statistics.median(o["gross"] for o in s), 2) if s else "",
                        days_to_sell_median=statistics.median(dts) if dts else "",
                        model_net_conservative=op.get("net_conservative", ""), model_sold_median=op.get("sold_median", ""),
                        model_box=op.get("box", ""), actual_box=next((o["box_actual"] for o in L if o["box_actual"]), ""),
                        model_lb=op.get("packed_lb", ""), actual_lb=next((o["packed_lb_actual"] for o in L if o["packed_lb_actual"]), ""),
                        own_verdict=verdict(L)))
    res.sort(key=lambda r: -r["realized_net_total"])
    cols = list(res[0]) if res else ["cid", "part", "bought", "sold", "realized_net_total", "realized_net_median", "days_to_sell_median", "own_verdict"]
    with open("data/my_results_by_part.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(res)

    sold = [o for o in out if o["sold"]]
    fr = [o["fee_rate"] for o in sold if o["fee_rate"] != ""]
    lv = [o["label_vs_model"] for o in sold if o["label_vs_model"] != ""]
    dts = [o["days_to_sell"] for o in sold if o["days_to_sell"] != ""]
    cal = dict(updated=today.isoformat(), parts_bought=len(out), parts_sold=len(sold), returns=sum(o["is_return"] for o in out),
               invested=round(sum(o["cost"] for o in out), 2), realized_net=round(sum(o["realized_net"] for o in sold), 2),
               cash_tied_up_unsold=round(sum(o["open_cost"] for o in out if not o["sold"]), 2),
               sell_through=round(len(sold) / len(out), 2) if out else None, median_days_to_sell=statistics.median(dts) if dts else None,
               fee_rate_actual_median=round(statistics.median(fr), 4) if fr else None, fee_rate_model=round(ASSUME["fvf_rate"] * (1 + ASSUME["buyer_sales_tax"]), 4),
               label_minus_model_median=round(statistics.median(lv), 2) if lv else None,
               note="When fee_rate_actual or label_minus_model drift from the model across 5+ sales, update ASSUME in scripts/analyze.py.")
    json.dump(cal, open("data/my_calibration.json", "w"), indent=1)

    print(f"bought {cal['parts_bought']} · sold {cal['parts_sold']} · returns {cal['returns']} · invested ${cal['invested']:.2f} · realized net ${cal['realized_net']:.2f} · unsold cost ${cal['cash_tied_up_unsold']:.2f}")
    if dts: print(f"median days to sell {cal['median_days_to_sell']}")
    if fr: print(f"eBay fees: actual {cal['fee_rate_actual_median']:.1%} of sale vs model {cal['fee_rate_model']:.1%}")
    if lv: print(f"labels: actual minus model ${cal['label_minus_model_median']:+.2f} (median)")
    for r in res: print(f"  {r['part'][:40]:40} sold {r['sold']}/{r['bought']} net ${r['realized_net_total']:>7.2f} model ${r['model_net_conservative'] or '?'} {r['own_verdict']}")

if __name__ == "__main__":
    main()
