import sys,os,csv,json,datetime; sys.path.insert(0,os.path.dirname(__file__)); import api
KW=["rav4 sun visor","toyota rav4 sun visor replacement","honda cr-v cargo cover","rav4 cargo cover","honda accord master window switch","honda civic master window switch",
"silverado interior door handle","silverado sun visor","silverado center console lid","f150 interior door handle","f150 master window switch","f150 center console lid",
"tacoma center console lid","tacoma climate control knob","toyota sienna sliding door handle","honda odyssey sliding door handle","grand caravan sliding door handle",
"jeep liberty window switch","trailblazer window switch","jeep grand cherokee window switch","jetta cupholder","bmw e46 cupholder","e90 door handle",
"g37 interior door handle","accord climate control display","acura tl climate control","jeep wrangler sun visor","jeep wrangler glove box","4runner center console lid",
"honda pilot center console lid","cr-v picnic table","ram 1500 center console lid","ram 1500 window switch","explorer cargo cover","outback cargo cover",
"highlander cargo cover","4x4 switch silverado","f150 4x4 switch","f150 third brake light","silverado third brake light","auto dimming rear view mirror","oem key fob",
"toyota center caps","altima master window switch","odyssey master window switch"]
out=[]; 
for k in KW:
    try: d=api.seo_volume(k); out.append(dict(keyword=k,us_monthly_search_volume=d.get("volume"),cpc=d.get("cpc"),competition=d.get("competition"),retrieved=datetime.date.today().isoformat(),source="api.seodata.dev v1/keyword (Google Ads-style estimate)"))
    except Exception as e:
        if "404" in str(e): out.append(dict(keyword=k,us_monthly_search_volume=0,cpc=0,competition=0,retrieved=datetime.date.today().isoformat(),source="api.seodata.dev (404 = no measurable volume)"))
        else: print("ERR",k,e); break
with open("data/search_volume.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
for o in sorted(out,key=lambda x:-(x["us_monthly_search_volume"] or 0)): print(o["us_monthly_search_volume"],o["keyword"])
print(api.seo_account().get("usage"))
