"""Report F: mobile field guide HTML (self-contained). 0 API calls. Re-run after analyze/match."""
import csv, json, os, sys, urllib.parse, collections
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C

sc = list(csv.DictReader(open("data/opportunity_scores.csv")))
gens = {r["gen_id"]: r for r in csv.DictReader(open("data/vehicles_generations.csv"))}
veh = list(csv.DictReader(open("data/yard_shopping_list_by_vehicle.csv")))
pns = {r["cid"]: r["top_part_numbers_by_title_frequency"] for r in csv.DictReader(open("data/oem_part_numbers.csv"))}
inv = list(csv.DictReader(open("data/junkyard_inventory.csv")))
COVR = {r["gen_id"]: r for r in csv.DictReader(open("data/coverage_matrix.csv"))}
COVS = json.load(open("data/coverage_summary.json"))
COV_LIST = [[r["gen_id"], f'{r["make"]} {r["model"]}', r["yard_years"], r["segment"], int(r["yard_total"]), int(r["richmond"]), int(r["southside"]), int(r["fort_lee"]),
             r["research_status_now"].split(":")[0], f'{r["components_tested_now"]}/{r["components_planned"]}',
             ", ".join(C.COMPONENTS[c]["name"].split(" (")[0] for c in r["components_queued"].split("; ") if c in C.COMPONENTS), int(r["priority_rank"])] for r in COVR.values()]
AVOID = {
 "sun_visor": "Front-end hits with deployed airbags often soil headliners/visors; skip faded, torn, sagging, or smoker-stained fabric.",
 "console_lid": "Skip cracked hinges, torn vinyl/leather, broken latch; color must be named in listing.",
 "overhead_console": "Skip if sunroof leaked (water stains on headliner) or lens/door hinges cracked.",
 "master_switch": "Skip door that took a side hit or sat with window open (water). Check every button clicks.",
 "hvac_control": "Skip flood cars (silt under carpet, rust on seat rails). Knobs must turn smoothly; no worn-off graphics.",
 "glove_box": "Skip cracked hinge pins / broken latch; color code.",
 "jack_kit": "Must be complete (jack + handle + lug wrench + bag/tray). Look under rear seat / behind seat.",
 "slide_door_handle": "Skip if paint is scratched; note paint code from door jamb.",
 "third_brake": "Skip hazed or cracked lens; check for water inside.",
 "cupholder": "Mechanism must open and close fully; skip any broken arms.",
 "auto_dim_mirror": "Skip mirrors with leaked gel (wavy edge/bubbles); keep the wiring cover.",
 "spare_cover": "Hard shell must be uncracked and the color should be common; large box shipping.",
 "cargo_table": "Legs and latches intact; bulky shipment.",
 "int_door_handle": "Chrome peeling or broken tabs = skip.",
}
EV = {r["cid"]: r for r in csv.DictReader(open("data/evidence_priority.csv"))} if os.path.exists("data/evidence_priority.csv") else {}
SPN = collections.defaultdict(list)
if os.path.exists("data/sold_part_numbers.csv"):
    for r in csv.DictReader(open("data/sold_part_numbers.csv")): SPN[r["cid"]].append(f'{r["part_number"]} (×{r["sold_listings"]} sold, ~${float(r["median_delivered"]):.0f})')
VER = {r["cid"]: r for r in csv.DictReader(open("data/oem_verification.csv"))} if os.path.exists("data/oem_verification.csv") else {}
import taxonomy as T
SHORT = []
for r in (csv.DictReader(open("data/first_trip_shortlist.csv")) if os.path.exists("data/first_trip_shortlist.csv") else []):
    gid = r["cid"].split("|")[0]; g = T.BY_ID.get(gid)
    don = [d for d in r["donors"].split(" | ") if d]
    SHORT.append(dict(r=r["rank"], v=f'{r["make"]} {r["donor_models"] or r["model"]}', y=r["years"], n=r["component_name"], yp=r["yard_price"], sv=r["sold_listings_90d"], sm=r["sold_median_delivered"],
                      net=r["net_at_sold"], mos=r["months_of_supply"], ask=r["used_median_ask"], pn="; ".join(SPN.get(r["cid"], [])[:4]), var=r["variant_notes"],
                      ver=VER.get(r["cid"], {}).get("finding", ""), don=don[:12], nd=len(don), q=r["check_search"],
                      sold="https://www.ebay.com/sch/i.html?" + urllib.parse.urlencode({"_nkw": r["check_search"], "LH_Sold": "1", "LH_Complete": "1", "LH_ItemCondition": "3000"})))
OPS = {r["cid"]: r for r in csv.DictReader(open("data/operational_audit.csv"))} if os.path.exists("data/operational_audit.csv") else {}
PLAN = []
for r in (csv.DictReader(open("data/first_trip_plan.csv")) if os.path.exists("data/first_trip_plan.csv") else []):
    o = OPS.get(r["cid"], {})
    PLAN.append(dict(o=r["order"], v=r["vehicle"], p=r["part"], st=r["yard"], row=r["row"], don=r["donor"], sd=r["set_date"], vin=r["vin"], bk=r["backups"],
                     yl=r["yard_price_likely"], yw=r["yard_price_worst"], mx=r["max_pay"], nc=r["net_conservative"], nm=r["net_median"], mn=r["removal_min"], te=r["test_where"],
                     tools=o.get("tools", ""), ident=o.get("ident", ""), steps=o.get("steps", ""), insp=o.get("inspect", ""), dfx=o.get("defects", ""),
                     pn=o.get("part_numbers", ""), box=o.get("box", ""), lb=o.get("packed_lb", ""), lab=o.get("ship_label", ""),
                     ref=[u for u in o.get("ref_listings", "").split(" | ") if u][:2]))
TS = json.load(open("data/first_trip_summary.json")) if os.path.exists("data/first_trip_summary.json") else {}
GEN_LIST = []
for gid, g in C.GENERATIONS.items():
    rows = [r for r in sc if r["gen_id"] == gid]
    parts = []
    for r in sorted(rows, key=lambda r: ({"CONDITIONAL BUY": 0, "RESEARCH REQUIRED": 1, "SKIP": 2}[r["classification"]], -float(r["score"]))):
        spec = C.COMPONENTS[r["component"]]
        q = f'{g[2]} {g[1].split("/")[0]} {spec["name"].split(" (")[0]}'
        parts.append(dict(n=spec["name"], c=r["classification"], y=r["yard_price"], m=r["max_acq_price"], s=r["exp_sale_real"], net=r["net_real"],
                          nc=r["net_cons"], no=r["net_opt"], a=r["used_n"], sl=r["used_sellers"], ap=r["aftermarket_pressure"], min=spec["mins"],
                          ev=EV.get(r["cid"], {}).get("evidence_verdict", ""), evr=EV.get(r["cid"], {}).get("verdict_reason", ""),
                          sm=EV.get(r["cid"], {}).get("sold_median", ""), sv=EV.get(r["cid"], {}).get("sold_units_90d", ""), sn=EV.get(r["cid"], {}).get("net_at_sold", ""),
                          t=spec["tools"], te=spec["test"], av=AVOID.get(r["component"], spec["notes"]), pn=pns.get(r["cid"], ""), conf=r["confidence"].split(" (")[0],
                          sold="https://www.ebay.com/sch/i.html?" + urllib.parse.urlencode({"_nkw": q, "LH_Sold": "1", "LH_Complete": "1", "LH_ItemCondition": "3000"})))
    gg = gens.get(gid, {})
    cv = COVR.get(gid, {})
    if not parts and not cv: continue  # not in the yard and no market data
    GEN_LIST.append(dict(id=gid, mk=g[0], md=g[1], yr=cv.get("gen_years") or g[2], why=g[4], yard=int(gg.get("chesterfield_count_2026_12_07", 0) or 0),
                         net=gg.get("net_per_donor_real", "0"), p=parts, st=cv.get("research_status_now", ""),
                         qd=[C.COMPONENTS[c]["name"] for c in cv.get("components_queued", "").split("; ") if c in C.COMPONENTS]))
GEN_LIST.sort(key=lambda x: -float(gens.get(x["id"], {}).get("opportunity_rating", 0) or 0))
DON = [dict(p=v["priority"], st=v["store"], row=v["row"], v=f'{v["year"]} {v["make"].title()} {v["model"]}', col=v["color"], set=v["set_date"], d=v["days_in_yard"],
            vin=v["vin"], t=v["targets"], net=v["total_net_real"], ex=v["expected_net_after_survival"], g=v["gen_id"]) for v in veh if int(v["n_targets"]) > 0][:60]
meta = dict(inv=inv[0]["retrieved"][:16].replace("T", " ") if inv else "", nveh=len(inv), cov=dict(pct1=COVS["pct_vehicles_researched"], now=COVS["vehicles_by_status_now"],
            planned=COVS["candidates_planned"], tested=COVS["candidates_tested"], gens=COVS["generations_present"]))
EVS = json.load(open("data/evidence_summary.json")) if os.path.exists("data/evidence_summary.json") else {}
meta["ev"] = dict(n=EVS.get("with_sold_data", 0), buy=EVS.get("buy", 0), ps=EVS.get("pass_sold", 0), ratio=EVS.get("sold_vs_ask_median_ratio"),
                  t=EVS.get("ask_conditional_buys_tested"), c=EVS.get("ask_conditional_buys_confirmed"))
data = json.dumps(dict(g=GEN_LIST, d=DON, meta=meta, c=COV_LIST, s=SHORT, pl=PLAN, ts=TS), separators=(",", ":")).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Junkyard Pull Guide</title>
<meta name="claude:search" content="A phone-first junkyard field guide for reselling small used OEM car parts on eBay. Search a vehicle by make, model or year to see which interior parts to pull, the maximum to pay, the expected eBay sale and net profit, what to inspect and which tools to bring. Styled like yellow yard tags on black, with a list of the best donor vehicles currently in the yard by row and a coverage table showing which vehicles in the yard have been researched and which part checks are still queued.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE work tool used one-handed in a salvage yard
   IDEA the yellow paint-marker stock tags and row signs of a pick-your-part yard
   PICTURE the search + tag cards themselves: each vehicle is a tag, each part a punched line with a verdict stamp
   COLOUR asphalt black, safety yellow, white tags, signal green/amber/red stamps
   TYPE Barlow Condensed for signage, Barlow for text
   LAYOUT sticky search bar; tabs (Vehicles / Today's donors / Rules); cards one column on phone, two at 900px+ */
:root{color-scheme:light dark;--bg:light-dark(#f4f1e8,#111110);--card:light-dark(#ffffff,#1c1b19);--ink:light-dark(#141414,#f1efe8);--mute:light-dark(#5b574f,#a9a399);--line:light-dark(#d9d4c7,#34322e);--y:#f2c200;--yk:#141414;--go:light-dark(#0f7a3d,#3ccf7a);--mb:light-dark(#9a5b00,#f0b44a);--no:light-dark(#b3261e,#ff7a70)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 Barlow,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3,.sig{font-family:"Barlow Condensed",Barlow,sans-serif;letter-spacing:-.01em;line-height:1.05;margin:0}
header{background:var(--yk);color:#fff;padding:16px max(4vw,16px) 12px;border-bottom:6px solid var(--y)}
header h1{font-size:clamp(32px,7vw,46px);color:var(--y)}
header p{margin:4px 0 0;color:#d8d4c8;font-size:14px}
.bar{position:sticky;top:0;z-index:5;background:var(--yk);padding:10px max(4vw,16px);display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.bar input{flex:1 1 220px;font:16px Barlow,sans-serif;padding:11px 14px;border-radius:8px;border:2px solid var(--y);background:#fff;color:#141414;min-height:46px}
.bar input:focus{outline:3px solid #fff;outline-offset:1px}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tabs button,.chip{font:600 15px Barlow,sans-serif;min-height:44px;padding:0 14px;border-radius:8px;border:2px solid var(--y);background:transparent;color:var(--y);cursor:pointer}
.tabs button[aria-pressed=true],.chip[aria-pressed=true]{background:var(--y);color:#141414}
button:focus-visible,a:focus-visible{outline:3px solid var(--go);outline-offset:2px}
main{padding:16px max(4vw,16px) 48px;max-width:1240px;margin:0 auto}
.note{font-size:14px;color:var(--mute);margin:0 0 14px;max-width:70ch}
.grid{display:grid;gap:14px;grid-template-columns:minmax(0,1fr)}
@media(min-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.tag{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.tag>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;padding:14px 16px;border-left:10px solid var(--y)}
.tag>summary::-webkit-details-marker{display:none}
.tag h2{font-size:26px}
.yr{font:700 20px "Barlow Condensed",sans-serif;color:var(--mute)}
.sum{grid-column:1/-1;font-size:14px;color:var(--mute);display:flex;flex-wrap:wrap;gap:4px 14px}
.sum b{color:var(--ink)}
.yard{font:700 15px "Barlow Condensed",sans-serif;background:var(--y);color:#141414;border-radius:6px;padding:2px 8px;align-self:start;white-space:nowrap}
.yard.z{background:transparent;color:var(--mute);border:1px solid var(--line)}
.part{border-top:1px dashed var(--line);padding:12px 16px}
.ph{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:baseline}
.ph h3{font-size:21px;flex:1 1 12em}
.st{font:700 14px "Barlow Condensed",sans-serif;padding:2px 8px;border-radius:5px;border:2px solid;white-space:nowrap}
.st.CB{color:var(--go)}.st.RR{color:var(--mb)}.st.SK{color:var(--no)}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(7.2em,1fr));gap:6px;margin:8px 0}
.nums div{background:color-mix(in srgb,var(--y) 14%,var(--card));border-radius:8px;padding:6px 8px}
.nums span{display:block;font-size:13px;color:var(--mute)}
.nums b{font:700 22px "Barlow Condensed",sans-serif;white-space:nowrap;font-variant-numeric:tabular-nums}
.part p{margin:4px 0;font-size:15px}
.part p em{font-style:normal;font-weight:600}
.part a{color:inherit;font-weight:600}
.skip{padding:10px 16px;border-top:1px dashed var(--line);font-size:14px;color:var(--mute)}
.don{width:100%;border-collapse:collapse;background:var(--card);font-size:15px}
.don th,.don td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.don th{font:700 15px "Barlow Condensed",sans-serif;background:var(--yk);color:var(--y)}
.don td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.row{font:700 18px "Barlow Condensed",sans-serif;white-space:nowrap}
.scroll{overflow-x:auto}
.rules{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))}
.rules section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.rules h2{font-size:24px;margin-bottom:6px}
.rules ul{margin:0;padding-left:20px}
.empty{padding:30px;text-align:center;color:var(--mute)}
@media(max-width:600px){.stack thead{display:none}.stack tr{display:grid;padding:8px 0;border-bottom:1px solid var(--line)}.stack td{display:flex;justify-content:space-between;gap:12px;border:0;padding:3px 10px}.stack td::before{content:attr(data-l);color:var(--mute);font-size:13px;flex:none}.stack td.n{text-align:right}}
</style></head><body>
<header><h1>Junkyard Pull Guide</h1><p id="meta">Chesterfield Auto Parts · eBay small OEM parts</p></header>
<div class="bar">
 <input id="q" type="search" placeholder="Search: tacoma, 2008 ram, visor, F-150…" aria-label="Search vehicles and parts" autocomplete="off">
 <div class="tabs" role="group" aria-label="View">
  <button id="t-trip" aria-pressed="false">First trip</button><button id="t-veh" aria-pressed="true">Vehicles</button><button id="t-don" aria-pressed="false">In yard now</button><button id="t-cov" aria-pressed="false">Coverage</button><button id="t-rul" aria-pressed="false">Rules</button>
 </div>
 <button class="chip" id="onlycb" aria-pressed="true">Pull-worthy only</button>
</div>
<main>
 <p class="note" id="ev">Green = <b>Buy · sold-verified</b> (real eBay sales in the last 90 days clear the profit bar). Amber = <b>verify first</b>: asking prices only, so check sold comps (sold prices run ~20% under asking). Red = skip, including parts that failed on sold data. Tap <b>Sold comps</b> to open eBay's sold listings.</p>
 <div id="view"></div>
</main>
<script>
{
const D=__DATA__;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const money=x=>{const v=parseFloat(x);return isNaN(v)?'—':'$'+(v>=100?v.toFixed(0):v.toFixed(v%1?2:0))};
const CL={'CONDITIONAL BUY':['RR','Verify first'],'RESEARCH REQUIRED':['RR','Check comps'],'SKIP':['SK','Skip']};
const evc=p=>p.ev==='BUY'?['CB','Buy · sold-verified']:p.ev==='PASS (sold data)'?['SK','Skip · sold data']:(CL[p.c]||['SK','Skip']);
const $=id=>document.getElementById(id);
let view='trip',only=true;
try{const s=JSON.parse(localStorage.getItem('jpg')||'{}');if(s.view)view=s.view;if(s.only===false)only=false;if(s.q)$('q').value=s.q}catch(e){}
$('meta').textContent=`Chesterfield Auto Parts · ${D.meta.nveh} vehicles in yard as of ${D.meta.inv} · re-run the scraper to refresh`;
const part=p=>{const c=evc(p);return `<div class="part"><div class="ph"><h3>${esc(p.n)}</h3><span class="st ${c[0]}">${c[1]}</span></div>
<div class="nums"><div><span>Yard price</span><b>${money(p.y)}</b></div><div><span>${p.sm?'Sold median':'Ask-based sale'}</span><b>${money(p.sm||p.s)}</b></div><div><span>${p.sm?'Net at sold':'Net (ask-based)'}</span><b>${money(p.sm?p.sn:p.net)}</b></div><div><span>Active listings</span><b>${esc(p.a)}</b></div></div>
${p.sm?`<p><b>Sold (last 90 days):</b> ${Math.round(+p.sv)} sold listings/90d, median ${money(p.sm)} delivered → net ${money(p.sn)}${p.ev!=='BUY'&&p.evr?' · '+esc(p.evr):''}</p>`:'<p><b>No sold data yet</b> — numbers below are asking prices; check sold comps before buying.</p>'}
<p><em>Range (asking-based):</em> net ${money(p.nc)} to ${money(p.no)} · ${esc(p.a)} active listings from ${esc(p.sl)} sellers · aftermarket pressure ${esc(p.ap)} · ${esc(p.conf)} confidence</p>
<p><em>Tools (${esc(p.min)} min):</em> ${esc(p.t)}</p><p><em>Inspect/test:</em> ${esc(p.te)}</p><p><em>Avoid:</em> ${esc(p.av)}</p>
${p.pn&&!p.pn.startsWith('(')?`<p><em>Part #s seen in titles (verify):</em> ${esc(p.pn)}</p>`:''}
<p><a href="${esc(p.sold)}" target="_blank" rel="noopener">Sold comps on eBay →</a></p></div>`};
function vehicles(q){
 const words=q.toLowerCase().split(/\s+/).filter(Boolean);
 const out=D.g.filter(g=>{const hay=(g.mk+' '+g.md+' '+g.yr+' '+g.p.map(p=>p.n).join(' ')).toLowerCase();
   const yrs=g.yr.split('-').map(Number);
   return words.every(w=>/^(19|20)\d\d$/.test(w)?(+w>=yrs[0]&&+w<=yrs[1]):hay.includes(w))});
 const keepP=p=>p.ev==='BUY'||(p.c!=='SKIP'&&p.ev!=='PASS (sold data)');
 const L=out.filter(g=>!only||g.p.some(keepP));
 if(!L.length)return '<div class="empty">No matching vehicle generation. Try a make or model name, or turn off "Pull-worthy only".</div>';
 return '<div class="grid">'+L.map(g=>{const keep=g.p.filter(p=>!only||keepP(p)).sort((a,b)=>(b.ev==='BUY')-(a.ev==='BUY')),sk=g.p.filter(p=>!keepP(p));
  const cb=g.p.filter(p=>p.ev==='BUY').length;
  return `<details class="tag"${words.length&&L.length<4?' open':''}><summary><h2>${esc(g.mk)} ${esc(g.md)}</h2><span class="yard${g.yard?'':' z'}">${g.yard?g.yard+' in yard':'none in yard'}</span>
  <div class="sum"><span class="yr">${esc(g.yr)}</span><span><b>${cb}</b> sold-verified buy${cb===1?'':'s'}</span><span>net/donor <b>${money(g.net)}</b></span><span>${esc(g.why)}</span></div></summary>
  ${keep.map(part).join('')}${only&&sk.length?`<div class="skip">Skip here: ${sk.map(p=>esc(p.n)).join(', ')}</div>`:''}
  ${g.qd&&g.qd.length?`<div class="skip"><b>Not yet researched</b> (${esc(g.st.split(':')[0])}): ${g.qd.map(esc).join(', ')}. Check sold comps before skipping this vehicle.</div>`:''}</details>`}).join('')+'</div>'}
function coverage(q){
 const w=q.toLowerCase().split(/\s+/).filter(Boolean);
 const L=D.c.filter(c=>w.every(x=>(c[1]+' '+c[0]+' '+c[2]+' '+c[3]+' '+c[8]+' '+c[10]).toLowerCase().includes(x))).sort((a,b)=>a[11]-b[11]);
 const m=D.meta.cov;
 return `<p class="note">Every generation in the yard (${m.gens} incl. long-tail buckets). The first research pass covered only <b>${m.pct1}%</b> of yard vehicles. Now: ${Object.entries(m.now).map(([k,v])=>`${esc(k)} ${v}`).join(' · ')} vehicles. ${m.tested} of ${m.planned} planned part checks have market data. QUEUED means no data yet, not "worthless".</p>
 <div class="scroll"><table class="don stack"><thead><tr><th>Pri</th><th>Vehicle</th><th>Years</th><th>Yard qty (Rich/South/FtLee)</th><th>Status</th><th>Parts tested</th><th>Queued</th></tr></thead><tbody>`+
 L.map(c=>`<tr><td data-l="Pri">${c[11]}</td><td data-l="Vehicle"><b>${esc(c[1])}</b></td><td data-l="Years">${esc(c[2])}</td><td data-l="Yard qty" class="n">${c[4]} (${c[5]}/${c[6]}/${c[7]})</td><td data-l="Status">${esc(c[8])}</td><td data-l="Tested" class="n">${esc(c[9])}</td><td data-l="Queued">${esc(c[10])}</td></tr>`).join('')+'</tbody></table></div>'}
function donors(q){
 const w=q.toLowerCase();const L=D.d.filter(d=>!w||(d.v+' '+d.st+' '+d.row+' '+d.col+' '+d.t).toLowerCase().includes(w));
 if(!L.length)return '<div class="empty">No donor vehicles match.</div>';
 return `<p class="note">Ranked by expected net × a survival guess (fresh arrivals still have their interior). Days = days since set in the yard.</p><div class="scroll"><table class="don stack"><thead><tr><th>#</th><th>Yard</th><th>Row</th><th>Vehicle</th><th>Color</th><th>Days</th><th>Pull</th><th>Net if present</th><th>VIN</th></tr></thead><tbody>`+
 L.map(d=>`<tr><td data-l="#">${esc(d.p)}</td><td data-l="Yard">${esc(d.st)}</td><td data-l="Row" class="row">${esc(d.row)}</td><td data-l="Vehicle"><b>${esc(d.v)}</b></td><td data-l="Color">${esc(d.col)}</td><td data-l="Days" class="n">${esc(d.d)}</td><td data-l="Pull">${esc(d.t.replace(/\(sell[^)]*\)/g,'').replace(/ ;/g,';'))}</td><td data-l="Net" class="n">${money(d.net)}</td><td data-l="VIN" style="font-size:13px">${esc(d.vin)}</td></tr>`).join('')+'</tbody></table></div>'}
function plan(){
 if(!D.pl||!D.pl.length)return '';
 const t=D.ts;
 return `<section class="plan"><h2>Trip 1 plan · ${esc((t.stores||[]).join(' + '))} · max ${money(t.spend_worst_case)} at the counter</h2>
 <p class="note">Walk these in order. <b>Max pay</b> = the highest price that still nets $15 at a low (25th-percentile) sale. Above it, leave the part. Expected net ${money(t.net_conservative_total)} conservative, ${money(t.net_median_total)} at median prices. Add-ons (A1, A2) only if the planned parts rang up cheap. Log every purchase in the ledger (data/my_ledger.csv).</p>`+
 D.pl.map(p=>`<details class="tag"><summary><h2>${esc(p.o)}. ${esc(p.p)} — ${esc(p.v)}</h2><span class="yard">${esc(p.row)}</span>
 <div class="sum"><span class="yr">${esc(p.don)}</span><span>max pay <b>${money(p.mx)}</b></span><span>net <b>${money(p.nc)}</b>–${money(p.nm)}</span><span>${esc(p.mn)} min · test ${esc(p.te)}</span></div></summary>
 <div class="part"><div class="nums"><div><span>Menu</span><b>${money(p.yl)}${p.yw!==p.yl?' / '+money(p.yw):''}</b></div><div><span>Max pay</span><b>${money(p.mx)}</b></div><div><span>Net (cons.)</span><b>${money(p.nc)}</b></div><div><span>Ship</span><b>${esc(p.box)} · ${esc(p.lb)} lb</b></div></div>
 <p><em>Donor:</em> ${esc(p.st)} row <b>${esc(p.row)}</b> · ${esc(p.don)} · set ${esc(p.sd)} · VIN ${esc(p.vin)}${p.bk?` · backups: ${esc(p.bk)}`:''}</p>
 <p><em>Identify:</em> ${esc(p.ident)}</p><p><em>Tools:</em> ${esc(p.tools)}</p><p><em>Remove:</em> ${esc(p.steps)}</p>
 <p><em>Inspect before paying:</em> ${esc(p.insp)}</p><p><em>Common defects:</em> ${esc(p.dfx)}</p>${p.pn?`<p><em>Part #:</em> ${esc(p.pn)}</p>`:''}
 <p><em>Photograph:</em> part in car, part-number label, donor VIN, color/trim tag.</p>
 <p>${p.ref.map((u,i)=>`<a href="${esc(u)}" target="_blank" rel="noopener">Sold example ${i+1} →</a>`).join(' · ')}</p></div></details>`).join('')+'</section><h2 style="margin:18px 0 6px">All 26 sold-verified parts</h2>'}
function trip(q){
 const w=q.toLowerCase().split(/\s+/).filter(Boolean);
 const L=D.s.filter(s=>w.every(x=>(s.v+' '+s.y+' '+s.n+' '+s.don.join(' ')).toLowerCase().includes(x)));
 const e=D.meta.ev;
 return (w.length?'':plan())+`<p class="note"><b>Buy only what is on this list.</b> Each item has actual eBay sales in the last 90 days (CompsAPI sold data, ${e.n} candidates checked): at least 6 sold listings, net ≥ $25 at the sold median after fees, shipping, returns and the yard price, ROI ≥ 1 and under 6 months of supply. Sold prices ran ${Math.round((1-e.ratio)*100)}% below asking at the median, and ${e.t-e.c} of ${e.t} asking-price "buys" failed on sold data.</p>`+
 (L.length?'<div class="grid">'+L.map(s=>`<details class="tag"><summary><h2>${esc(s.r)}. ${esc(s.v)} — ${esc(s.n.split(' (')[0])}</h2><span class="yard${s.nd?'':' z'}">${s.nd} in yard</span>
 <div class="sum"><span class="yr">${esc(s.y)}</span><span>sold median <b>${money(s.sm)}</b></span><span>net <b>${money(s.net)}</b></span><span><b>${Math.round(+s.sv)}</b> sold/90d</span><span>${esc(s.mos)} mo supply</span></div></summary>
 <div class="part"><div class="nums"><div><span>Yard price</span><b>${money(s.yp)}</b></div><div><span>Sold median</span><b>${money(s.sm)}</b></div><div><span>Net at sold</span><b>${money(s.net)}</b></div><div><span>Asking median</span><b>${money(s.ask)}</b></div></div>
 ${s.var?`<p><em>By variant:</em> ${esc(s.var)}</p>`:''}${s.pn?`<p><em>Part #s in sold titles:</em> ${esc(s.pn)}</p>`:''}${s.ver?`<p><em>Check:</em> ${esc(s.ver)}</p>`:''}
 <p><em>Donors:</em> ${s.don.map(esc).join(' · ')||'none right now'}</p><p><a href="${esc(s.sold)}" target="_blank" rel="noopener">Recheck sold comps →</a></p></div></details>`).join('')+'</div>':'<div class="empty">No shortlist item matches.</div>')}
const RULES=`<div class="rules">
<section><h2>Before you go</h2><ul><li>Re-run the inventory scrape and match; open "In yard now".</li><li>Set Chesterfield Wishlist texts for Tacoma, 4Runner, Wrangler, GX/Lexus, F-150 2015+, Super Duty, Ram, Pilot, Sienna, Element, MX-5.</li><li>$1 admission + waiver. No jacks or torches. Closed-toe shoes. Entry ends 30 min before close.</li><li>Yard hours M–Th 9–5, F–Su 8–5.</li></ul></section>
<section><h2>Bring</h2><ul><li>Trim-tool set, Torx T10–T50, 7–19 mm sockets, stubby + long screwdrivers, pick, needle-nose</li><li>Headlamp, gloves, zip bags + marker for part numbers</li><li>9V/CR2032 + small multimeter for quick checks</li><li>Phone for sold comps and photos of the donor's VIN / color tag</li></ul></section>
<section><h2>Donor red flags</h2><ul><li>Flood: silt under carpet, rusty seat rails, foggy clusters → skip all electronics</li><li>Front hit with airbags out: visors/headliner often damaged</li><li>Side hit: skip door switches and handles on that side</li><li>Windows left open or sunroof leaks: water-stained trim, corroded switches</li><li>Smoker cars: odor + yellowed fabric on visors and lids</li></ul></section>
<section><h2>Never pull for resale</h2><ul><li>Airbags, clocksprings, seat belts / pretensioners, steering-wheel controls needing airbag removal</li><li>Modules needing VIN programming (TIPM 2011+, BCM, ECM) and key fobs unless you list them as needing programming</li><li>Bumpers, glass, wheels, engines, anything that won't ship in a box under ~10 lb</li></ul></section>
<section><h2>At the counter</h2><ul><li>Fixed menu prices: visor $7, console lid $8, overhead light $10, master switch $15, heater control $15–28, glove box $22, cargo cover $14, jack $12.</li><li>Keep the receipt: 30-day cash-back guarantee.</li><li>Record the donor VIN, color code and part numbers per part.</li></ul></section>
<section><h2>Listing rules</h2><ul><li>Title: years + make + model + part + side + color + OEM part #</li><li>Fill compatibility from the part number, not just the donor</li><li>Free shipping, 30-day returns; photos of latch, hinge, connector, labels</li><li>Unsold at 45 days: −10%. At 60 days: −10% + 2–4% promoted. At 120 days: liquidate.</li></ul></section></div>`;
function render(){
 const q=$('q').value.trim();
 $('view').innerHTML=view==='trip'?trip(q):view==='veh'?vehicles(q):view==='don'?donors(q):view==='cov'?coverage(q):RULES;
 $('onlycb').style.display=view==='veh'?'':'none';
 for(const [k,id] of [['trip','t-trip'],['veh','t-veh'],['don','t-don'],['cov','t-cov'],['rul','t-rul']])$(id).setAttribute('aria-pressed',String(view===k));
 $('onlycb').setAttribute('aria-pressed',String(only));
 try{localStorage.setItem('jpg',JSON.stringify({view,only,q}))}catch(e){}
}
$('q').addEventListener('input',render);
$('t-veh').onclick=()=>{view='veh';render()};$('t-trip').onclick=()=>{view='trip';render()};$('t-don').onclick=()=>{view='don';render()};$('t-rul').onclick=()=>{view='rul';render()};$('t-cov').onclick=()=>{view='cov';render()};
$('onlycb').onclick=()=>{only=!only;render()};
render();
}
</script></body></html>"""
open("reports/F_field_guide.html", "w").write(HTML.replace("__DATA__", data))
print("field guide bytes", os.path.getsize("reports/F_field_guide.html"))
