"""Scrape Chesterfield Auto Parts yard inventory (public search pages; robots.txt allows).
Polite: 1 request / ~1.2s. Output: data/junkyard_inventory.csv + .json with retrieval timestamp."""
import re, html, time, json, csv, sys, urllib.request, urllib.parse, http.cookiejar, datetime, os
BASE="https://chesterfieldauto.com/search-our-inventory-by-location"
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders=[("User-Agent","Mozilla/5.0 (personal parts research; low rate)")]
def get(url,data=None):
    time.sleep(1.2)
    return op.open(url,data=urllib.parse.urlencode(data).encode() if data else None,timeout=60).read().decode("utf-8","replace")
MAKES=sys.argv[1].split(",") if len(sys.argv)>1 else None
home=get(BASE)
makes=re.findall(r'<option value="(\d+)">([^<]+)</option>',re.search(r'id="selected-make".*?</select>',home,re.S).group(0))
WANT={"ACURA","AUDI","BMW","BUICK","CADILLAC","CHEVROLET","CHRYSLER","DODGE","FORD","GMC","HONDA","HYUNDAI","INFINITI","JEEP","KIA","LEXUS","LINCOLN","MAZDA","MERCEDES-BENZ","MERCURY","MINI","MITSUBISHI","NISSAN","RAM","SUBARU","TOYOTA","VOLKSWAGEN","VOLVO","SCION","SATURN","PONTIAC","GENESIS","LAND ROVER","PORSCHE","TESLA"}
rows=[]; seen=set(); now=datetime.datetime.now().isoformat(timespec="seconds")
for mid,mname in makes:
    if mname.upper() not in WANT or (MAKES and mname.upper() not in MAKES): continue
    p=get(f"{BASE}?SelectedMake.Id={mid}")
    tok=re.search(r'__RequestVerificationToken" type="hidden" value="([^"]+)',p).group(1)
    models=re.findall(r'<option[^>]*value="(\d+)"[^>]*>([^<]*)',re.search(r'id="selected-model".*?</select>',p,re.S).group(0))
    for modid,modname in models:
        r=get(f"{BASE}?SelectedMake.Id={mid}",{"SelectedMake":mid,"BasicSearch.ModelId":modid,"BasicSearch.BeginYear":"1962","BasicSearch.EndYear":"2026","__RequestVerificationToken":tok})
        tb=re.search(r'<tbody>(.*?)</tbody>',r,re.S)
        if not tb: continue
        for tr in re.findall(r'<tr>(.*?)</tr>',tb.group(1),re.S):
            tds=[re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",x))).strip() for x in re.findall(r'<td>(.*?)</td>',tr,re.S)]
            tgt=re.search(r'data-target="#([^"]+)"',tr)
            if len(tds)<10: continue
            key=tgt.group(1) if tgt else ""
            if key in seen: continue   # the site can list one car under two model entries
            if key: seen.add(key)
            vin=key[len(tds[2].replace(" ","").replace("-","")):] if key else ""
            # find photo urls in modal for this key
            pics=[]
            if key:
                mm=re.search(r'id="%s".*?</div>\s*</div>\s*</div>'%re.escape(key),r,re.S)
                if mm: pics=re.findall(r'src="(https://api\.yardsmartapp\.com[^"]+)"',mm.group(0))[:3]
            rows.append(dict(store=tds[1],make=tds[2],model=tds[3],year=tds[4],color=tds[5],body=tds[6],engine=tds[7],row=tds[8],set_date=tds[9],stock_key=key,vin=vin,photo_count=len(pics),photo1=pics[0] if pics else "",retrieved=now,source="chesterfieldauto.com/search-our-inventory-by-location"))
        print(mname,modname,len(rows),flush=True)
if not rows: sys.exit("no vehicles scraped: the site layout may have changed; old inventory kept")
os.makedirs("data",exist_ok=True)
with open("data/junkyard_inventory.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(rows,open("data/junkyard_inventory.json","w"),indent=1)
print("TOTAL",len(rows))
