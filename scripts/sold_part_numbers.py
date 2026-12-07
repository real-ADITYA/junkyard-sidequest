"""Mine OEM part numbers from SOLD titles (CompsAPI cache via data/compsapi_sold_items.csv). 0 API calls.
A part number repeated across independent sold listings, with consistent prices, is the strongest fitment key we have
short of the OEM catalog. Output: data/sold_part_numbers.csv"""
import csv, re, collections, statistics
TOK = re.compile(r"(?<![A-Za-z0-9])([A-Z0-9]{2,6}(?:-[A-Z0-9]{2,7}){1,3}|[0-9]{8}[A-Z]{0,2}|[0-9]{5}[A-Z][0-9]{4,5}[A-Z]?|[0-9][A-Z][0-9]{7}[A-Z]?)(?![A-Za-z0-9])")
def plausible(t):
    d = sum(c.isdigit() for c in t)
    if d < 5 or len(t.replace("-", "")) < 7: return False
    if re.fullmatch(r"(19|20)\d\d-(19|20)\d\d", t) or re.fullmatch(r"\d{2}-\d{2}(-\d{2})*", t): return False
    if re.fullmatch(r"[0-9]{1,3}K", t): return False
    return True
agg = collections.defaultdict(lambda: collections.defaultdict(list))
for r in csv.DictReader(open("data/compsapi_sold_items.csv")):
    if r["kept"] != "True": continue
    for t in set(TOK.findall(r["title"].upper())):
        if plausible(t): agg[r["cid"]][t].append(float(r["delivered_price"]))
with open("data/sold_part_numbers.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cid", "part_number", "sold_listings", "median_delivered", "min", "max", "provenance"])
    for cid, d in sorted(agg.items()):
        for t, ps in sorted(d.items(), key=lambda kv: -len(kv[1])):
            if len(ps) >= 2:
                w.writerow([cid, t, len(ps), round(statistics.median(ps), 2), min(ps), max(ps), "seller titles of SOLD listings (CompsAPI, last 90d); verify in OEM catalog"])
print(sum(1 for _ in open("data/sold_part_numbers.csv")) - 1, "part numbers with >=2 sold listings")
