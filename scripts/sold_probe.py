"""Pull estimatedSoldQuantity (lifetime units sold on that listing) via Browse getItem for best-match listings.
Only multi-quantity listings can show >0 (single-qty listings end when sold). Cached + logged."""
import sys,os,csv,json,urllib.parse,collections; sys.path.insert(0,os.path.dirname(__file__)); import api
def get_item(iid):
    url="https://api.ebay.com/buy/browse/v1/item/"+urllib.parse.quote(iid)
    def fetch():
        st,d=api._http(url,{"Authorization":"Bearer "+api.ebay_token(),"X-EBAY-C-MARKETPLACE-ID":"EBAY_US"})
        api._log("ebay","browse/getItem",{"id":iid},st,False)
        return d if st==200 else {"error":st}
    r,hit,_=api._cached("ebay_item",url,fetch); return r["data"]
def _single_cached(iid):
    url="https://api.ebay.com/buy/browse/v1/item/"+urllib.parse.quote(iid)
    pth=os.path.join(api.CACHE,"ebay_item",__import__("hashlib").sha1(url.encode()).hexdigest()[:16]+".json")
    return json.load(open(pth))["data"] if os.path.exists(pth) else None
BULK={}
def prefetch(ids):
    """Uncached ids go through bulk getItems (20 per call, separate buy.browse.item.bulk quota); cached singles are reused."""
    need=[i for i in ids if _single_cached(i) is None and i not in BULK]
    for k in range(0,len(need),20):
        chunk=need[k:k+20]
        try: d=api.ebay_get_items(chunk)
        except Exception as e: print("bulk ERR",e); continue
        for it in d.get("items",[]) or []: BULK[it.get("itemId")]=it
def get_item_any(iid):
    return _single_cached(iid) or BULK.get(iid) or {}
# Usage: sold_probe.py TOP PER   -> probe the best-match listings of the top candidates (uses API for uncached ids)
#        sold_probe.py cached    -> rebuild from every listing whose getItem response is already cached (no API calls)
CACHED=len(sys.argv)>1 and sys.argv[1]=="cached"
top=int(sys.argv[1]) if len(sys.argv)>1 and not CACHED else 40
per=int(sys.argv[2]) if len(sys.argv)>2 else 3
scores=[r for r in csv.DictReader(open("data/opportunity_scores.csv")) if CACHED or r["classification"] in ("CONDITIONAL BUY","RESEARCH REQUIRED")]
if not CACHED: scores=scores[:top]
items=collections.defaultdict(list)
for r in csv.DictReader(open("data/active_listings_items.csv")): items[(r["cid"],r["cond_class"])].append(r)
pick=lambda cid,cls: [it for it in items[(cid,cls)] if _single_cached(it["itemId"])] if CACHED else items[(cid,cls)][:(per if cls=="NEW" else max(2,per-1))]
out=[]
if not CACHED: prefetch([it["itemId"] for s in scores for cls in ("USED","NEW") for it in pick(s["cid"],cls)])
for s in scores:
    for cls in ("USED","NEW"):
        for it in pick(s["cid"],cls):   # file order == eBay best-match order
            d=get_item_any(it["itemId"])
            if not d or "error" in d: continue
            ea=(d.get("estimatedAvailabilities") or [{}])[0]
            out.append(dict(cid=s["cid"],cond_class=cls,itemId=it["itemId"],title=it["title"],price=it["price"],seller=it["seller"],
              est_available=ea.get("estimatedAvailableQuantity"),est_sold=ea.get("estimatedSoldQuantity"),created=d.get("itemCreationDate","")[:10],
              returns=json.dumps(d.get("returnTerms",{}).get("returnsAccepted")),return_period=(d.get("returnTerms",{}).get("returnPeriod") or {}).get("value"),
              brand=d.get("brand"),mpn=next((a.get("value") for a in d.get("localizedAspects",[]) or [] if a.get("name") in ("Manufacturer Part Number","OE/OEM Part Number")),None)))
if not out: sys.exit("nothing probed; data/sold_quantity_probe.csv left unchanged")
with open("data/sold_quantity_probe.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
n=len(out); pos=[o for o in out if (o["est_sold"] or 0)>0]
print("probed",n,"with sold>0:",len(pos))
for o in sorted(pos,key=lambda o:-(o["est_sold"] or 0))[:30]: print(o["cond_class"],o["est_sold"],o["est_available"],o["price"],o["cid"][:30],o["title"][:60])
