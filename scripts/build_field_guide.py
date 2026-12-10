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
data = json.dumps(dict(g=GEN_LIST, d=DON, meta=meta, c=COV_LIST), separators=(",", ":")).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Junkyard Pull Guide</title>
<meta name="claude:search" content="A phone-first junkyard field guide for reselling small used OEM car parts on eBay. Search a vehicle by make, model or year to see which interior parts to pull, the maximum to pay, the expected eBay sale and net profit, what to inspect and which tools to bring. With a list of the best donor vehicles currently in the yard by row and a coverage table showing which vehicles in the yard have been researched and which part checks are still queued.">
<style>
body{font:14px/1.4 system-ui,sans-serif;margin:0 auto;padding:8px;max-width:960px}
h1{font-size:20px;margin:0}h2{font-size:15px;margin:0;display:inline}h3{font-size:14px;margin:0;display:inline}
header p,.note,.sum,.skip,.empty{color:#666;font-size:13px;margin:2px 0 6px}
.bar{position:sticky;top:0;background:Canvas;padding:4px 0;display:flex;flex-wrap:wrap;gap:4px}
.bar input{flex:1 1 200px;font:inherit;padding:4px}
button{font:inherit;padding:2px 8px}button[aria-pressed=true]{font-weight:bold}
.tabs{display:flex;gap:4px;flex-wrap:wrap}
details{border-bottom:1px solid #ccc;padding:4px 0}summary{cursor:pointer}
.sum span,.yard{margin-right:10px}.yard{font-weight:bold;float:right}
.part{padding:4px 0 4px 12px;border-top:1px dotted #ccc}.part p{margin:2px 0}.part p em{font-style:normal;font-weight:bold}
.nums{display:flex;flex-wrap:wrap;gap:12px;margin:2px 0}.nums span{color:#666;margin-right:4px}
.st{font-size:12px;margin-left:6px}.st.CB{color:green}.st.RR{color:#a60}.st.SK{color:#b00}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:left;padding:2px 6px;border-bottom:1px solid #ddd;vertical-align:top}td.n{text-align:right}
.scroll{overflow-x:auto}.tog{display:inline-block;margin:0 8px 6px 0;cursor:pointer}.rules ul{margin:2px 0 8px;padding-left:18px}
</style></head><body>
<header><h1>Junkyard Pull Guide</h1><p id="meta">Chesterfield Auto Parts · eBay small OEM parts</p></header>
<div class="bar">
 <input id="q" type="search" placeholder="Search: tacoma, 2008 ram, visor, F-150…" aria-label="Search vehicles and parts" autocomplete="off">
 <div class="tabs" role="group" aria-label="View">
  <button id="t-veh" aria-pressed="true">Vehicles</button><button id="t-don" aria-pressed="false">In yard now</button><button id="t-cov" aria-pressed="false">Coverage</button>
 </div>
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
let view='veh',only=true;
try{const s=JSON.parse(localStorage.getItem('jpg')||'{}');if(['veh','don','cov'].includes(s.view))view=s.view;if(s.only===false)only=false;if(s.q)$('q').value=s.q}catch(e){}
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
 const tog=`<label class="tog"><input type="checkbox" id="only"${only?' checked':''}> Pull-worthy parts only</label> <span class="note">${L.length} of ${out.length} generations</span>`;
 if(!L.length)return tog+'<div class="empty">No matching vehicle generation. Try a make or model name, or untick "Pull-worthy parts only".</div>';
 return tog+'<div class="grid">'+L.map(g=>{const keep=g.p.filter(p=>!only||keepP(p)).sort((a,b)=>(b.ev==='BUY')-(a.ev==='BUY')),sk=g.p.filter(p=>!keepP(p));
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
function render(){
 const q=$('q').value.trim();
 $('view').innerHTML=view==='don'?donors(q):view==='cov'?coverage(q):vehicles(q);
 for(const [k,id] of [['veh','t-veh'],['don','t-don'],['cov','t-cov']])$(id).setAttribute('aria-pressed',String(view===k));
 try{localStorage.setItem('jpg',JSON.stringify({view,only,q}))}catch(e){}
}
$('q').addEventListener('input',render);
$('t-veh').onclick=()=>{view='veh';render()};$('t-don').onclick=()=>{view='don';render()};$('t-cov').onclick=()=>{view='cov';render()};
$('view').addEventListener('change',e=>{if(e.target.id==='only'){only=e.target.checked;render();$('only').focus()}});
render();
}
</script></body></html>"""
open("reports/F_field_guide.html", "w").write(HTML.replace("__DATA__", data))
print("field guide bytes", os.path.getsize("reports/F_field_guide.html"))
