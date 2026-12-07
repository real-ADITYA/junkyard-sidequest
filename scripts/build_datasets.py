"""Derived datasets for Report H (0 API calls)."""
import csv, collections, statistics, json, sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C

sc = list(csv.DictReader(open("data/opportunity_scores.csv")))
inv = list(csv.DictReader(open("data/junkyard_inventory.csv")))
from match_yard import GEN_MATCH, years

# components.csv
with open("data/components.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["component_key", "name", "ebay_query", "yard_price_line", "pkg_lb", "box_in", "removal_min", "tools", "test", "programming", "return_risk", "notes"])
    for k, v in C.COMPONENTS.items():
        w.writerow([k, v["name"], v["q"] if isinstance(v["q"], str) else " | ".join(v["q"]), v["yard_item"], v["lb"], v["box"], v["mins"], v["tools"], v["test"], v["prog"], v["risk"], v["notes"]])

# vehicles_generations.csv
import taxonomy as T
yard_ct = collections.Counter(T.gen_id(v) for v in inv)
cov = {r["gen_id"]: r for r in csv.DictReader(open("data/coverage_matrix.csv"))} if os.path.exists("data/coverage_matrix.csv") else {}
gens = []
for gid, g in C.GENERATIONS.items():
    rows = [r for r in sc if r["gen_id"] == gid]
    cb = [r for r in rows if r["classification"] == "CONDITIONAL BUY"]
    nets = sorted([float(r["net_real"]) for r in cb], reverse=True)
    gens.append(dict(gen_id=gid, make=g[0], model=g[1], years=g[2], ebay_compat=g[3], why=g[4], components_tested=len(rows),
                     conditional_buys=len(cb), research_required=sum(r["classification"] == "RESEARCH REQUIRED" for r in rows),
                     best_components="; ".join(f'{r["component_name"]} (${r["net_real"]})' for r in sorted(cb, key=lambda r: -float(r["net_real"]))[:4]),
                     net_per_donor_real=round(sum(nets), 2), max_component_score=max([float(r["score"]) for r in rows] or [0]),
                     total_used_listings=sum(int(r["used_n"]) for r in rows), chesterfield_count_2026_12_07=yard_ct[gid],
                     components_planned=len(g[5]), research_status=cov.get(gid, {}).get("research_status_now", "not in yard"),
                     segment=cov.get(gid, {}).get("segment", ""), coverage_priority_rank=cov.get(gid, {}).get("priority_rank", "")))
for g in gens:
    g["opportunity_rating"] = round(min(40, g["net_per_donor_real"] / 3) + min(30, g["max_component_score"] * 0.3) + min(30, g["chesterfield_count_2026_12_07"] * 1.5), 1)
gens.sort(key=lambda g: -g["opportunity_rating"])
with open("data/vehicles_generations.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(gens[0].keys())); w.writeheader(); w.writerows(gens)

# interchangeability.csv: part-number tokens seen under >1 generation (title evidence only)
pn = collections.defaultdict(lambda: collections.Counter())
for r in csv.DictReader(open("data/oem_part_numbers_from_listings.csv")):
    pn[(r["part_number_token"], r["component"])][r["gen_id"]] += int(r["listing_title_mentions"])
with open("data/interchangeability.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["part_number_token", "component", "generations_seen", "gen_ids", "total_title_mentions", "evidence_level", "caveat"])
    for (tok, comp), c in sorted(pn.items(), key=lambda x: (-len(x[1]), -sum(x[1].values()))):
        if sum(c.values()) < 2: continue
        w.writerow([tok, comp, len(c), "|".join(sorted(c)), sum(c.values()),
                    "multi-generation title co-occurrence" if len(c) > 1 else "single generation, repeated",
                    "Seller titles are not authoritative. Confirm in OEM catalog (e.g., dealer parts site) before listing fitment."])

# oem_part_numbers.csv : top tokens per candidate
top = collections.defaultdict(list)
for r in csv.DictReader(open("data/oem_part_numbers_from_listings.csv")):
    top[(r["gen_id"], r["component"])].append((int(r["listing_title_mentions"]), r["part_number_token"]))
with open("data/oem_part_numbers.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cid", "top_part_numbers_by_title_frequency", "verification_status"])
    for (g, c), L in sorted(top.items()):
        L.sort(reverse=True)
        w.writerow([f"{g}|{c}", "; ".join(f"{t} (x{n})" for n, t in L[:5] if n >= 2) or "(no repeated token)", "UNVERIFIED - mined from seller titles"])

# competitors.csv
items = list(csv.DictReader(open("data/active_listings_items.csv")))
S = collections.defaultdict(list)
for i in items:
    if i["cond_class"] == "USED": S[i["seller"]].append(i)
comp = []
for s, L in S.items():
    if len(L) < 25: continue
    pr = [float(i["price"]) for i in L]
    titles = [i["title"] for i in L]
    makes = collections.Counter(i["cid"].split("-")[0] for i in L)
    comps = collections.Counter(i["cid"].split("|")[-1] for i in L)
    comp.append(dict(seller=s, feedback_score=L[0]["fb"], listings_in_sample=len(L), candidates_covered=len({i["cid"] for i in L}),
                     median_price=round(statistics.median(pr), 2), free_ship_share=round(sum(1 for i in L if i["ship"] in ("0.0", "0")) / len(L), 2),
                     median_listing_age_days=int(statistics.median([int(i["age"]) for i in L if i["age"]])) if any(i["age"] for i in L) else None,
                     pct_titles_with_part_number=round(sum(1 for t in titles if re.search(r"\d{5}-|\b\d{8}\b|[A-Z0-9]{4}-[A-Z0-9]{4,6}-[A-Z]{1,3}|\b68\d{6}[A-Z]{2}", t)) / len(titles), 2),
                     pct_titles_oem=round(sum(1 for t in titles if "oem" in t.lower()) / len(titles), 2),
                     pct_titles_with_color=round(sum(1 for t in titles if re.search(r"\b(black|gray|grey|tan|beige|brown|graphite|charcoal|ivory)\b", t.lower())) / len(titles), 2),
                     top_make_prefixes="; ".join(f"{k}:{v}" for k, v in makes.most_common(4)),
                     top_components="; ".join(f"{k}:{v}" for k, v in comps.most_common(4)),
                     sample_title=titles[0]))
comp.sort(key=lambda r: -r["listings_in_sample"])
with open("data/competitors.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(comp[0].keys())); w.writeheader(); w.writerows(comp)

# source_references.csv
refs = [
 ("eBay Browse API item_summary/search", "https://developer.ebay.com/api-docs/buy/browse/resources/item_summary/methods/search", "active listings, asking prices, fitment-filtered", "2026-12-07"),
 ("eBay Browse API getItem (estimatedSoldQuantity)", "https://developer.ebay.com/api-docs/buy/browse/resources/item/methods/getItem", "lifetime units sold on multi-quantity listings", "2026-12-07"),
 ("eBay Developer Analytics rate_limit", "https://developer.ebay.com/api-docs/developer/analytics/resources/rate_limit/methods/getRateLimits", "quota per API for this keyset", "2026-12-07"),
 ("Chesterfield Auto Parts inventory search", "https://chesterfieldauto.com/search-our-inventory-by-location", "yard vehicles, rows, set dates, VINs", "2026-12-07"),
 ("Chesterfield Auto Parts price list", "https://chesterfieldauto.com/price-list", "fixed menu prices + core charges", "2026-12-07"),
 ("Chesterfield Auto Parts FAQ / Visitors guide", "https://chesterfieldauto.com/FAQ", "$1 admission, 30-day cash-back guarantee (60/90-day optional), no jacks/torches", "2026-12-07"),
 ("seodata.dev keyword API", "https://www.seodata.dev/docs", "US monthly search volume", "2026-12-07"),
 ("eBay US per-order fee", "https://www.ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4364", "$0.40 per order over $10 (verify)", "2026-12-07"),
 ("USPS Ground Advantage commercial sample rates", "https://www.ship.com/post/usps-commercial-rates-explained", "1 lb zone 5 ~$8.74, 5 lb ~$13.48 (Apr 2026 list)", "2026-12-07"),
 ("eBay community: Ground Advantage update Jul 25 2026", "https://community.ebay.com/forum/announcements-57928/topic/usps-ground-advantage-rate-update-effective-july-25-2026-470919/", "eBay label rate change", "2026-12-07"),
]
with open("data/source_references.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["source", "url", "used_for", "retrieved"]); w.writerows(refs)
print("ok", len(gens), len(comp))
