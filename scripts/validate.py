"""Stage-2 validation: for every candidate, 2 Browse calls (USED + NEW, vehicle compatibility filter).
All responses cached, so re-running costs 0 calls. Writes:
 data/active_market_observations.csv  (one row per candidate; ACTIVE/asking data only)
 data/active_listings_items.csv       (item-level evidence, deduped by itemId)
 data/oem_part_numbers_from_listings.csv (part-number tokens mined from listing titles, with frequency)"""
import relevance as REL
import sys, os, csv, re, json, datetime, statistics, collections
sys.path.insert(0, os.path.dirname(__file__))
import api, candidates as C

TODAY = datetime.datetime(2026, 12, 7, tzinfo=datetime.timezone.utc)
PN = {
 "Toyota": r"\b\d{5}-\d{5}\b", "Lexus": r"\b\d{5}-\d{5}\b",
 "Honda": r"\b\d{5}-[A-Z0-9]{3}-[A-Z0-9]{3,4}\b", "Acura": r"\b\d{5}-[A-Z0-9]{3}-[A-Z0-9]{3,4}\b",
 "Nissan": r"\b\d{5}-[A-Z0-9]{5}\b", "Infiniti": r"\b\d{5}-[A-Z0-9]{5}\b",
 "Hyundai": r"\b\d{5}-[A-Z0-9]{5}\b", "Kia": r"\b\d{5}-[A-Z0-9]{5}\b",
 "Subaru": r"\b\d{5}[A-Z]{2}\d{3}\b", "Mazda": r"\b[A-Z0-9]{4}-\d{2}-\d{3}[A-Z]?\b|\b[A-Z]{2}\d{2}-\d{2}-\d{3}\b",
 "Ford": r"\b[0-9A-Z]{4}-[0-9A-Z]{4,6}-[A-Z]{1,4}\b",
 "Chevrolet/GMC": r"\b(?:1[0-9]|2[0-9]|8[0-9])\d{6}\b", "Chevrolet": r"\b(?:1[0-9]|2[0-9]|8[0-9])\d{6}\b", "Chevrolet/GMC/Buick": r"\b(?:1[0-9]|2[0-9]|8[0-9])\d{6}\b",
 "Dodge": r"\b(?:0?5\d{6}|68\d{6})[A-Z]{2}\b", "Ram": r"\b(?:0?5\d{6}|68\d{6})[A-Z]{2}\b", "Jeep": r"\b(?:0?5\d{6}|68\d{6})[A-Z]{2}\b",
 "Dodge/Chrysler": r"\b(?:0?5\d{6}|68\d{6})[A-Z]{2}\b", "Chrysler/Dodge": r"\b(?:0?5\d{6}|68\d{6})[A-Z]{2}\b",
 "Volkswagen": r"\b[1-8][A-Z0-9]\d\s?\d{3}\s?\d{3}\s?[A-Z]{0,3}\b", "Audi": r"\b[48][A-Z0-9]\d\s?\d{3}\s?\d{3}\s?[A-Z]{0,3}\b",
 "BMW": r"\b\d{7}\b|\b\d{11}\b", "Mercedes-Benz": r"\bA?\s?\d{3}\s?\d{3}\s?\d{2}\s?\d{2}\b", "Volvo": r"\b\d{8}\b|\b3\d{7}\b",
}
OEM_WORDS = ("oem", "genuine", "factory", "original")

def age_days(s):
    try: return (TODAY - datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))).days
    except Exception: return None

def analyse(resp, comp, exact_only=True, gid=None):
    spec = C.COMPONENTS[comp]
    items = []
    for it in resp.get("itemSummaries", []) or []:
        if exact_only and it.get("compatibilityMatch") not in (None, "EXACT"): continue
        if gid and not REL.relevant(gid, it.get("title", "")): continue
        t = it.get("title", "").lower()
        if any(m.lower() not in t for m in spec["must"]): continue
        if any(x.lower() in t for x in spec["excl"]): continue
        try: p = float(it["price"]["value"])
        except Exception: continue
        ship = None
        for so in it.get("shippingOptions", []) or []:
            v = so.get("shippingCost", {}).get("value")
            if v is not None: ship = float(v); break
        items.append(dict(itemId=it.get("itemId"), title=it.get("title"), price=p, ship=ship, total=p + (ship or 0),
                          seller=(it.get("seller") or {}).get("username"), fb=(it.get("seller") or {}).get("feedbackScore"),
                          condition=it.get("condition"), match=it.get("compatibilityMatch"), age=age_days(it.get("itemCreationDate", "")),
                          url=it.get("itemWebUrl"), options=",".join(it.get("buyingOptions", []))))
    return items

def stats(items):
    pr = sorted(i["price"] for i in items)
    if not pr: return dict(n=0)
    q = lambda f: pr[min(len(pr) - 1, int(f * len(pr)))]
    ages = [i["age"] for i in items if i["age"] is not None]
    sellers = collections.Counter(i["seller"] for i in items)
    return dict(n=len(items), p25=q(.25), median=round(statistics.median(pr), 2), p75=q(.75), min=pr[0], max=pr[-1],
                free_ship=round(sum(1 for i in items if i["ship"] == 0) / len(items), 2),
                sellers=len(sellers), top_seller_share=round(sellers.most_common(1)[0][1] / len(items), 2),
                med_age_days=int(statistics.median(ages)) if ages else None,
                share_listed_30d=round(sum(1 for a in ages if a <= 30) / len(ages), 2) if ages else None)

def run():
    rows, allitems, pns = [], {}, collections.Counter()
    pn_ctx = collections.defaultdict(set)
    # Priority order from the coverage audit; without eBay credentials only cached responses are used
    # (uncached candidates stay QUEUED in data/research_queue.csv instead of failing).
    pri = {}
    if os.path.exists("data/coverage_matrix.csv"):
        pri = {r["gen_id"]: int(r["priority_rank"]) for r in csv.DictReader(open("data/coverage_matrix.csv"))}
    online = bool(api.ENV.get("EBAY_APP_ID") and api.ENV.get("EBAY_CERT_ID"))
    budget = int(sys.argv[sys.argv.index("--max-calls") + 1]) if "--max-calls" in sys.argv else 10**9
    jobs = sorted([(gid, g, comp) for gid, g in C.GENERATIONS.items() for comp in g[5]], key=lambda j: pri.get(j[0], 9999))
    queued = 0
    # Pairs whose discovery sample (>=5 used listings) already shows a loss at 85% of median ask are not re-queried.
    dm = {(r["gen_id"], r["component"]): r for r in csv.DictReader(open("data/discovered_market.csv"))} if os.path.exists("data/discovered_market.csv") else {}
    screened = []
    for k, (gid, g, comp) in enumerate(jobs):
        make, model, years, compat, why, _ = g
        spec = C.COMPONENTS[comp]
        try:
            qs = spec["q"] if isinstance(spec["q"], list) else [spec["q"]]
            origin = C.ORIGIN.get((gid, comp), "hypothesis")
            if origin != "legacy":
                qs = qs[:1]  # expansion candidates: one query string (USED + NEW) to conserve calls
                d = dm.get((gid, comp))
                if d and int(d["listings_in_sample"]) >= 5 and d["screen_net_real"] not in ("", "None") and float(d["screen_net_real"]) < 0 \
                        and any(api.ebay_search(qq, condition="USED", compat=compat, cache_only=True) is None for qq in qs):
                    screened.append(dict(cid=f"{gid}|{comp}", gen_id=gid, component=comp, origin=origin, discovery_listings=d["listings_in_sample"],
                                         discovery_median_ask=d["median_ask"], screen_net_real=d["screen_net_real"],
                                         reason="discovery sample shows a loss at 85% of median ask; not re-queried"))
                    continue
            used, new = {"total": 0, "itemSummaries": []}, {"total": 0, "itemSummaries": []}
            need = sum(api.ebay_search(qq, condition=c, compat=compat, cache_only=True) is None for qq in qs for c in ("USED", "NEW"))
            if online and need and api.LIVE["browse_search"] + need > budget:
                queued += 1; continue
            if not online and any(api.ebay_search(qq, condition=c, compat=compat, cache_only=True) is None for qq in qs for c in ("USED", "NEW")):
                queued += 1; continue
            for qq in qs:
                u = api.ebay_search(qq, condition="USED", compat=compat); n = api.ebay_search(qq, condition="NEW", compat=compat)
                seen = {i["itemId"] for i in used["itemSummaries"]}
                used["itemSummaries"] += [i for i in u.get("itemSummaries", []) or [] if i["itemId"] not in seen]; used["total"] += u.get("total", 0)
                seen = {i["itemId"] for i in new["itemSummaries"]}
                new["itemSummaries"] += [i for i in n.get("itemSummaries", []) or [] if i["itemId"] not in seen]; new["total"] += n.get("total", 0)
        except Exception as e:
            print("ERR", gid, comp, e); continue
        ui, ni = analyse(used, comp, gid=gid), analyse(new, comp, gid=gid)
        su, sn = stats(ui), stats(ni)
        new_oem = [i for i in ni if any(w in i["title"].lower() for w in OEM_WORDS)]
        new_am = [i for i in ni if i not in new_oem]
        rx = PN.get(make.split("/")[0], PN.get(make))
        if rx:
            for i in ui + new_oem:
                for m in set(re.findall(rx, i["title"].upper())):
                    pns[(gid, comp, m.replace(" ", ""))] += 1
        for i in ui: allitems[i["itemId"]] = dict(i, cid=f"{gid}|{comp}", cond_class="USED")
        for i in ni: allitems.setdefault(i["itemId"], dict(i, cid=f"{gid}|{comp}", cond_class="NEW"))
        rows.append(dict(cid=f"{gid}|{comp}", gen_id=gid, make=make, model=model, years=years, component=comp, component_name=spec["name"],
                         query=" | ".join(spec["q"]) if isinstance(spec["q"], list) else spec["q"], compat=compat, api_total_used=used.get("total", 0), api_total_new=new.get("total", 0),
                         used_exact_n=su.get("n"), used_p25=su.get("p25"), used_median=su.get("median"), used_p75=su.get("p75"),
                         used_min=su.get("min"), used_max=su.get("max"), used_free_ship=su.get("free_ship"), used_sellers=su.get("sellers"),
                         used_top_seller_share=su.get("top_seller_share"), used_med_age_days=su.get("med_age_days"), used_share_listed_30d=su.get("share_listed_30d"),
                         new_exact_n=sn.get("n"), new_oem_n=len(new_oem), new_aftermarket_n=len(new_am),
                         new_am_median=round(statistics.median([i["price"] for i in new_am]), 2) if new_am else None,
                         new_am_min=min([i["price"] for i in new_am]) if new_am else None,
                         new_oem_median=round(statistics.median([i["price"] for i in new_oem]), 2) if new_oem else None,
                         retrieved=datetime.date.today().isoformat(), evidence="eBay Browse API active listings (asking prices); not sold data",
                         origin=C.ORIGIN.get((gid, comp), "")))
        if k % 25 == 0: print(k, len(jobs), gid, comp, su.get("n"), su.get("median"), flush=True)
    # cross-make
    for xid, (brand, comp, q) in C.CROSS.items():
        used = api.ebay_search(q, condition="USED", category_ids="6000")
        ui = analyse(used, comp, exact_only=False); su = stats(ui)
        for i in ui: allitems[i["itemId"]] = dict(i, cid=xid, cond_class="USED")
        rows.append(dict(cid=xid, gen_id=xid, make=brand, model="(multi)", years="", component=comp, component_name=C.COMPONENTS[comp]["name"], query=q, compat="",
                         api_total_used=used.get("total", 0), used_exact_n=su.get("n"), used_p25=su.get("p25"), used_median=su.get("median"), used_p75=su.get("p75"),
                         used_min=su.get("min"), used_max=su.get("max"), used_free_ship=su.get("free_ship"), used_sellers=su.get("sellers"),
                         used_top_seller_share=su.get("top_seller_share"), used_med_age_days=su.get("med_age_days"), used_share_listed_30d=su.get("share_listed_30d"),
                         retrieved=datetime.date.today().isoformat(), evidence="eBay Browse API active listings, keyword only (no fitment filter)"))
    os.makedirs("data", exist_ok=True)
    keys = sorted({k for r in rows for k in r}, key=lambda k: list(rows[0].keys()).index(k) if k in rows[0] else 99)
    with open("data/active_market_observations.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    with open("data/active_listings_items.csv", "w", newline="") as f:
        fl = ["cid", "cond_class", "itemId", "title", "price", "ship", "total", "seller", "fb", "condition", "match", "age", "options", "url"]
        w = csv.DictWriter(f, fieldnames=fl, extrasaction="ignore"); w.writeheader(); w.writerows(allitems.values())
    with open("data/oem_part_numbers_from_listings.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["gen_id", "component", "part_number_token", "listing_title_mentions", "provenance"])
        for (gid, comp, pn), n in sorted(pns.items(), key=lambda x: (x[0][0], x[0][1], -x[1])):
            w.writerow([gid, comp, pn, n, "regex-mined from active eBay titles 2026-12-07; seller-supplied, verify against OEM catalog"])
    with open("data/screened_out_by_discovery.csv", "w", newline="") as f:
        fl = ["cid", "gen_id", "component", "origin", "discovery_listings", "discovery_median_ask", "screen_net_real", "reason"]
        w = csv.DictWriter(f, fieldnames=fl); w.writeheader(); w.writerows(screened)
    print("rows", len(rows), "items", len(allitems), "pn tokens", len(pns), "queued (not cached / over budget)", queued, "screened", len(screened), "live calls", api.LIVE["browse_search"])

if __name__ == "__main__":
    run()
