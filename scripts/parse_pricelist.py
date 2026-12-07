import re, csv, sys
src = sys.argv[1]
t = open(src).read()
rows = re.findall(r'^\s*"?(.+?)"?\s*\|\s*(\$[\d.]+|WE DO NOT SELL)\s*\|\s*(\$[\d.]+)?\s*\|', t, re.M)
with open("data/chesterfield_price_list.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["part_name", "price_usd", "core_usd", "retrieved", "source"])
    for a, b, c in rows:
        w.writerow([a.strip(), b.replace("$", ""), (c or "").replace("$", ""), "2026-12-07", "https://chesterfieldauto.com/price-list"])
print(len(rows))
print([r for r in rows if r[0].strip() > "TRUNK"])
