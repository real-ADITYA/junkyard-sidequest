"""Guards for the money math every BUY/PASS verdict depends on. Run from the repo root:
python3 -m unittest discover tests"""
import os, sys, csv, datetime, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "scripts"))
from analyze import econ
import ledger, compsapi_run, api

class Econ(unittest.TestCase):
    def test_small_part(self):   # console lid: 3 lb, small box, $8 at the yard, sells for $60 delivered
        e = econ(60.0, dict(lb=3, box="16x12x6", mins=5, risk="low"), 8.0)
        self.assertEqual((e["fees"], e["ship"], e["pack"], e["yard_cost_taxed"], e["net"]), (9.05, 11.75, 1.5, 8.48, 24.92))

    def test_oversize_box(self):  # headlight: dimensional weight and the long-side surcharge drive the label to $52
        e = econ(150.0, dict(lb=9, box="28x18x14", mins=30, risk="med-high"), 16.0)
        self.assertEqual((e["ship"], e["dim_wt"], e["net"]), (52.0, 42.5, 35.02))

ROW = dict(trip_id="T1", status="sold", cid="X|y", part="lid", yard_price_paid="8", tax_paid=".48", admission_share=".2", packed_lb_actual="3",
           box_actual="16x12x6", list_date="2026-12-11", sold_date="2026-12-20", sale_price="58", shipping_charged="0", label_cost="11.2",
           ebay_fees="8.3", promoted_fee="0", supplies_cost="1", returned="", refund_amount="")

class Ledger(unittest.TestCase):
    def test_sold_row(self):
        o = ledger.settle(ROW, datetime.date(2026, 12, 30))
        self.assertEqual((o["cost"], o["expenses"], o["realized_net"], o["days_to_sell"]), (8.68, 20.5, 28.82, 9))

    def test_refund_comes_off(self):
        o = ledger.settle(dict(ROW, status="returned", returned="Y", refund_amount="58"), datetime.date(2026, 12, 30))
        self.assertEqual(o["realized_net"], -29.18)

    def test_planned_row_is_not_money(self):
        self.assertIsNone(ledger.settle(dict(ROW, status="planned"), datetime.date(2026, 12, 30)))

    def test_unsold_part_is_demoted(self):
        o = ledger.settle(dict(ROW, status="listed", sold_date="", sale_price=""), datetime.date(2027, 3, 1))
        self.assertEqual(ledger.verdict([o]), "PASS (unsold)")

class CompsReserve(unittest.TestCase):
    def test_stale_usage_counter_is_not_trusted(self):
        # run 1 read used=81 and made 5 paid calls; run 2 reads a stale 81 straight after
        month = datetime.date.today().strftime("%Y-%m")
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="") as fh:
            w = csv.writer(fh); w.writerow(["timestamp", "api", "endpoint", "params", "http_status", "from_cache", "note"])
            w.writerow([f"{month}-01T10:00:00", "compsapi", "v1/usage", "{}", 200, False, "free: does not count; used=81"])
            for _ in range(5): w.writerow([f"{month}-01T10:01:00", "compsapi", "v1/sold", "{}", 200, False, "counts toward plan"])
            w.writerow([f"{month}-01T10:02:00", "compsapi", "v1/sold", "{}", 200, True, ""])   # cache hit: free
            w.writerow([f"{month}-01T10:03:00", "compsapi", "v1/usage", "{}", 200, False, "free: does not count; used=81"])
        old, api.LOG = api.LOG, fh.name
        try: self.assertEqual(compsapi_run.used_estimate(81), 86)
        finally: api.LOG = old; os.remove(fh.name)

if __name__ == "__main__":
    unittest.main()
