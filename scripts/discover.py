"""Market-driven opportunity discovery + request planner (expanded research, 2026-12-07).

  python3 scripts/discover.py --plan            # 0 API calls: writes data/research_queue.csv with every planned request,
                                                #   its priority, and whether the cache already answers it
  python3 scripts/discover.py --run [--max-calls N]
                                                # executes uncached requests in priority order (needs .env with EBAY_APP_ID/EBAY_CERT_ID)
  python3 scripts/discover.py --mine            # 0 API calls: mines whatever discovery responses are cached

Stages (all requests cached forever under data/cache/ebay_browse, logged in data/api_request_log.csv):
  A1 discovery   per generation in the yard: Browse search with NO keyword, category 6030 (Car & Truck Parts), USED,
                 eBay fitment filter for that vehicle, fieldgroups=MATCHING_ITEMS,CATEGORY_REFINEMENTS.
                 -> which part categories carry used listings for THIS vehicle + 200 listing titles/prices.
  A2 sub-category discovery: up to 3 small-part sub-categories found in A1 (interior, switches, gauges, modules,
                 lighting, A/C-heating controls...), 200 listings each. Market-led, not a predetermined list.
  B  shared parts  one USED + one NEW query per cross-platform group (generations_all.SHARED).
  C  validation    validate.py USED + NEW, fitment-filtered, for every (generation, component) candidate:
                   legacy + failure-pattern hypotheses + components discovered in A (data/discovered_components.json).
  D  sold probe    sold_probe.py getItems on the best-match listings of promising candidates.
Titles are mapped to component types by TAXO below (first match wins). Types with no spec are reported as
"discovered, needs spec" so nothing the market shows is silently dropped.
"""
import sys, os, csv, json, re, statistics, collections, argparse, urllib.parse, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import api, candidates as C, generations_all as GA
import analyze as AN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SMALL_CAT_WORDS = ("interior", "switch", "gauge", "computer", "module", "lighting", "lamp", "air conditioning", "heating", "climate",
                   "electrical", "audio", "navigation", "mirror", "door", "console", "key", "cruise", "control")
BIG_CAT_WORDS = ("engine", "transmission", "drivetrain", "suspension", "steering & suspension", "brake", "exhaust", "wheel", "tire",
                 "body", "bumper", "seat", "glass", "radiator", "fuel")

# (component key, regex on lower-cased title). Keys not in candidates.COMPONENTS are reported but not auto-validated.
TAXO = [
 ("tcm", r"transmission control module|\btcm\b|\btcu\b|powershift module"),
 ("ecm", r"engine control module|\becm\b|\bpcm\b|engine computer|powertrain control"),
 ("bcm", r"body control module|\bbcm\b|\bbsi\b|\bsam module"),
 ("tipm", r"\btipm\b|totally integrated power"),
 ("fuse_box", r"fuse box|fuse relay|junction box|relay box|power distribution"),
 ("abs_mod", r"\babs\b.*(module|pump|unit)|anti.?lock brake.*(module|pump)"),
 ("escl", r"steering (column )?lock|\bescl\b"),
 ("frm", r"footwell module|\bfrm\d?\b"),
 ("apim", r"\bsync\b.*module|\bapim\b"),
 ("tccm", r"transfer case control module|\btccm\b"),
 ("tc_motor", r"transfer case (shift |encoder )?motor|4wd actuator|4x4 actuator"),
 ("amp", r"amplifier|\bamp\b|bose amp|jbl amp"),
 ("mfd", r"multi.?function display|\bmfd\b|info display"),
 ("nav_radio", r"\bradio\b|receiver|head unit|navigation|\bnav\b|cd player|stereo|touch ?screen|uconnect|mylink|entune|display screen|\bscreen\b"),
 ("cluster", r"instrument cluster|gauge cluster|speedometer|\bcluster\b"),
 ("hvac_control", r"climate control|heater control|a/?c control|hvac control|temp(erature)? control|ac heater control"),
 ("mechanical", r"compressor|alternator|starter|wiper motor|\bhose\b|a/?c line|\bpedal\b|condenser|\bpump\b|solenoid|brochure|manual|weather ?strip|run channel"),
 ("master_switch", r"master (power )?window switch|window master|driver (side )?(power )?window switch|power window master"),
 ("mirror_switch", r"mirror switch|mirror control switch"),
 ("headlight_switch", r"headlight switch|head light switch|headlamp switch|headlights? switch"),
 ("combo_switch", r"combination switch|multi.?function switch|turn signal switch|wiper switch|column switch|clock ?spring.*switch"),
 ("fourwd_switch", r"(4wd|4x4|four wheel drive).{0,12}switch"),
 ("seat_switch", r"seat switch"),
 ("overhead_console", r"overhead console|dome light|map light|sunroof switch|interior lights?"),
 ("steering_wheel", r"steering wheel"),
 ("other_switch", r"\bswitch\b"),
 ("keypad", r"keypad"),
 ("key_fob", r"key fob|keyless (entry )?remote|smart key|remote key|transmitter"),
 ("ign_cyl", r"ignition (switch|lock|cylinder)"),
 ("ign_skim", r"\bskim\b|wireless ignition|\bwin module"),
 ("clockspring", r"clock ?spring"),
 ("backup_cam", r"camera"),
 ("auto_dim_mirror", r"rear ?view mirror|inside mirror|interior mirror"),
 ("side_mirror", r"(side|door|wing) (view )?mirror|power mirror|\bmirror\b"),
 ("headlight", r"headlight|head light|headlamp"),
 ("tail_light", r"tail ?light|tail ?lamp"),
 ("third_brake", r"third brake|3rd brake|high mount|\bchmsl\b"),
 ("fog_light", r"fog (light|lamp)"),
 ("corner_light", r"corner|park(ing)? (light|lamp)|turn signal|side marker|marker (light|lamp)|back ?up (light|lamp)|daytime running|\bdrl\b"),
 ("jack_kit", r"\bjack\b"),
 ("storage_tray", r"cubby|storage|ash ?tray|\btray\b|coin holder|pocket"),
 ("relay", r"\brelay\b"),
 ("slide_motor", r"sliding door motor|slide door motor|power slide.*motor"),
 ("slide_door_handle", r"sliding door handle|slide door handle"),
 ("int_door_handle", r"(interior|inside|inner) door handle"),
 ("ext_door_handle", r"(exterior|outside|outer) door handle|door handle"),
 ("door_lock_act", r"door lock actuator|door latch|lock actuator"),
 ("window_reg", r"window regulator|window motor"),
 ("liftgate_mod", r"liftgate (control )?module|power liftgate"),
 ("console_lid", r"console lid|armrest lid|console arm ?rest|armrest"),
 ("glove_box", r"glove ?box"),
 ("cupholder", r"cup ?holder"),
 ("sun_visor", r"sun ?visor"),
 ("headrest", r"head ?rest"),
 ("cargo_cover", r"cargo cover|tonneau|privacy cover"),
 ("spare_cover", r"spare tire cover"),
 ("center_cap", r"center cap|hub ?cap|wheel cover"),
 ("shift_knob", r"shift knob|gear knob"),
 ("shifter", r"shifter|gear selector|shift lever"),
 ("blower_motor", r"blower motor|blower resistor|blend door"),
 ("throttle_body", r"throttle body"),
 ("sensor", r"sensor"),
 ("eps_motor", r"power steering (motor|column)|eps motor"),
 ("speaker", r"speaker|subwoofer|tweeter"),
 ("antenna", r"antenna"),
 ("air_vent", r"air vent|\bvent\b"),
 ("module_other", r"control module|\bmodule\b"),
 ("harness", r"harness|wiring"),
 ("heavy", r"rack and pinion|rack & pinion|steering gear|trunk lid|deck lid|tailgate|liftgate|\bdoor\b|spoiler|grille|intercooler|muffler|exhaust|evaporator|heater core|housing|canister|engine assembly|\bengine\b|transmission assembly|\btransmission\b|transfer case|axle|differential|seat|bumper|hood|fender|door shell|radiator|condenser|strut|knuckle|wheel|rim\b|tire"),
 ("trim_panel", r"trim|bezel|panel|molding|cover|shield"),
]
TAXO_RX = [(k, re.compile(rx)) for k, rx in TAXO]

def classify(title):
    t = title.lower()
    for k, rx in TAXO_RX:
        if rx.search(t): return k
    return "unclassified"

def gen_rows():
    """Generations present in the yard, in coverage-priority order."""
    p = os.path.join(ROOT, "data", "coverage_matrix.csv")
    if not os.path.exists(p): sys.exit("run scripts/coverage_audit.py first")
    return [r for r in csv.DictReader(open(p)) if r["defined_generation"] == "True"]

def compat_of(gid):
    return C.GENERATIONS[gid][3]

def a1(gid, cache_only):
    return api.ebay_search(None, category_ids="6030", condition="USED", compat=compat_of(gid),
                           fieldgroups="MATCHING_ITEMS,CATEGORY_REFINEMENTS", cache_only=cache_only)

PREFERRED_CATS = ["33694", "33572", "33707", "33542"]  # Interior; Starters, Alternators, ECUs & Wiring; Lighting; A/C & Heating
def small_cats(resp, k=4):
    dist = (resp or {}).get("refinement", {}).get("categoryDistributions", []) or []
    pref = [d for i in PREFERRED_CATS for d in dist if d.get("categoryId") == i]
    if pref: return pref[:k]
    keep = [d for d in dist if any(w in d.get("categoryName", "").lower() for w in SMALL_CAT_WORDS)
            and not any(w in d.get("categoryName", "").lower() for w in BIG_CAT_WORDS)]
    keep.sort(key=lambda d: -int(d.get("matchCount", 0)))
    return keep[:k]

def a2(gid, cat_id, cache_only):
    return api.ebay_search(None, category_ids=str(cat_id), condition="USED", compat=compat_of(gid),
                           fieldgroups="MATCHING_ITEMS,CATEGORY_REFINEMENTS", cache_only=cache_only)

def validation_jobs():
    """Every (gen, comp, condition, query) validate.py would request, with cache status."""
    jobs = []
    so_path = os.path.join(ROOT, "data", "screened_out_by_discovery.csv")
    screened = {(r["gen_id"], r["component"]) for r in csv.DictReader(open(so_path))} if os.path.exists(so_path) else set()
    for gid, g in C.GENERATIONS.items():
        for comp in g[5]:
            if (gid, comp) in screened: continue  # validate.py skips these (discovery sample already shows a loss)
            spec = C.COMPONENTS[comp]
            qs = spec["q"] if isinstance(spec["q"], list) else [spec["q"]]
            if C.ORIGIN.get((gid, comp), "hypothesis") != "legacy": qs = qs[:1]  # same rule as validate.py
            for q in qs:
                for cond in ("USED", "NEW"):
                    hit = api.ebay_search(q, condition=cond, compat=g[3], cache_only=True) is not None
                    jobs.append((gid, comp, cond, q, hit))
    return jobs

def plan(args):
    gens = gen_rows()
    pri = {r["gen_id"]: (int(r["priority_rank"]), float(r["priority_score"]), int(r["yard_total"])) for r in gens}
    q = []
    for r in gens:
        gid = r["gen_id"]
        hit = a1(gid, True) is not None
        q.append(dict(stage="A1 discovery", gen_id=gid, component="(all categories)", condition="USED", query="(no keyword) cat 6030 + fitment",
                      compat=compat_of(gid), priority_rank=pri[gid][0], yard_total=pri[gid][2], cached=hit, calls_if_uncached=1))
        resp = a1(gid, True)
        cats = small_cats(resp) if resp else [None] * 4
        for c in cats:
            hit2 = bool(c) and a2(gid, c["categoryId"], True) is not None
            q.append(dict(stage="A2 sub-category discovery", gen_id=gid, component=(c or {}).get("categoryName", "(decided after A1)"), condition="USED",
                          query=f'cat {(c or {}).get("categoryId", "?")} + fitment', compat=compat_of(gid), priority_rank=pri[gid][0],
                          yard_total=pri[gid][2], cached=hit2, calls_if_uncached=1))
    for sid, comp, gl, compat, why in GA.SHARED:
        mk, md = compat.split("|")
        ys = [(GA_by[g]["y0"] + GA_by[g]["y1"]) // 2 for g in gl if g in GA_by]
        cs = f"Year:{ys[0] if ys else 2010};Make:{mk};Model:{md}"
        spec = C.COMPONENTS[comp]; qq = spec["q"][0] if isinstance(spec["q"], list) else spec["q"]
        for cond in ("USED", "NEW"):
            hit = api.ebay_search(qq, condition=cond, compat=cs, cache_only=True) is not None
            q.append(dict(stage="B shared-platform", gen_id=sid, component=comp, condition=cond, query=qq, compat=cs,
                          priority_rank=min((pri.get(g, (999,))[0] for g in gl), default=999), yard_total=sum(pri.get(g, (0, 0, 0))[2] for g in gl),
                          cached=hit, calls_if_uncached=1))
    for gid, comp, cond, qq, hit in validation_jobs():
        q.append(dict(stage="C validation", gen_id=gid, component=comp, condition=cond, query=qq, compat=compat_of(gid),
                      priority_rank=pri.get(gid, (999,))[0], yard_total=pri.get(gid, (0, 0, 0))[2], cached=hit, calls_if_uncached=1,
                      origin=C.ORIGIN.get((gid, comp), "")))
    q.sort(key=lambda r: ({"A1 discovery": 0, "A2 sub-category discovery": 1, "B shared-platform": 2, "C validation": 3}[r["stage"]], r["priority_rank"]))
    for i, r in enumerate(q, 1): r["order"] = i
    keys = ["order", "stage", "priority_rank", "gen_id", "yard_total", "component", "origin", "condition", "query", "compat", "cached", "calls_if_uncached"]
    with open(os.path.join(ROOT, "data", "research_queue.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(q)
    tot = collections.Counter(); cached = collections.Counter()
    for r in q:
        tot[r["stage"]] += 1; cached[r["stage"]] += r["cached"]
    # validation of yard-present generations only (gens not in the yard are lower value)
    yard_val = [r for r in q if r["stage"] == "C validation" and r["yard_total"] > 0]
    summ = dict(stages={s: dict(requests=tot[s], cached=cached[s], new_calls=tot[s] - cached[s]) for s in tot},
                new_calls_total=sum(tot[s] - cached[s] for s in tot),
                validation_new_calls_yard_gens=sum(1 for r in yard_val if not r["cached"]),
                sold_probe_estimate_calls="~1 getItems call per 20 listings; ~150-300 calls for the top 300-600 candidates",
                ebay_browse_default_daily_quota=5000)
    json.dump(summ, open(os.path.join(ROOT, "data", "research_queue_summary.json"), "w"), indent=1)
    print(json.dumps(summ, indent=1))

GA_by = {g["gid"]: g for g in GA.GENS}

def mine():
    """Turn cached discovery responses into per-generation market maps + discovered component lists."""
    gens = gen_rows()
    out, disc, cats_out = [], {}, []
    for r in gens:
        gid = r["gen_id"]
        resp = a1(gid, True)
        if resp is None: continue
        items = list(resp.get("itemSummaries", []) or [])
        for d in (resp.get("refinement", {}) or {}).get("categoryDistributions", []) or []:
            cats_out.append(dict(gen_id=gid, category_id=d.get("categoryId"), category=d.get("categoryName"), used_listings=d.get("matchCount")))
        for c in small_cats(resp):
            r2 = a2(gid, c["categoryId"], True)
            if r2:
                items += r2.get("itemSummaries", []) or []
                for d in (r2.get("refinement", {}) or {}).get("categoryDistributions", []) or []:
                    if d.get("categoryId") != c["categoryId"]:
                        cats_out.append(dict(gen_id=gid, category_id=d.get("categoryId"), category=f'{c["categoryName"]} > {d.get("categoryName")}', used_listings=d.get("matchCount")))
        seen, by = set(), collections.defaultdict(list)
        for it in items:
            if it.get("itemId") in seen or it.get("compatibilityMatch") not in (None, "EXACT", "POSSIBLE"): continue
            seen.add(it.get("itemId"))
            try: p = float(it["price"]["value"])
            except Exception: continue
            by[classify(it.get("title", ""))].append((p, (it.get("seller") or {}).get("username")))
        tested = set(C.LEGACY_GENERATIONS.get(gid, (0, 0, 0, 0, 0, []))[5])
        new = []
        for comp, L in by.items():
            pr = sorted(p for p, _ in L)
            med = statistics.median(pr)
            spec = comp in C.COMPONENTS
            sellers = len({s for _, s in L})
            net = None
            if spec:
                e = AN.econ(AN.ASSUME["sold_discount"] * med, C.COMPONENTS[comp], AN.yard_price(C.COMPONENTS[comp]["yard_item"]))
                net = e and e["net"]
            status = ("already tested" if comp in tested else "hypothesis" if comp in GA_by.get(gid, {}).get("hyp", []) else
                      "NEW - auto-queued" if spec and len(L) >= 5 and sellers >= 3 and net is not None and net >= 15 else
                      "discovered, needs spec" if not spec and comp not in ("heavy", "mechanical", "unclassified", "trim_panel", "sensor", "other_switch", "harness", "steering_wheel", "air_vent", "relay") and len(L) >= 5 and med >= 40 else "below threshold")
            if status == "NEW - auto-queued": new.append(comp)
            out.append(dict(gen_id=gid, component=comp, listings_in_sample=len(L), median_ask=round(med, 2), p75_ask=pr[int(.75 * (len(pr) - 1))],
                            sellers=sellers, has_spec=spec, screen_net_real=net, status=status))
        if new: disc[gid] = new
    if out:
        with open(os.path.join(ROOT, "data", "discovered_market.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(sorted(out, key=lambda r: (r["gen_id"], -r["listings_in_sample"])))
    if cats_out:
        with open(os.path.join(ROOT, "data", "discovered_categories.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(cats_out[0].keys())); w.writeheader(); w.writerows(cats_out)
    json.dump(disc, open(os.path.join(ROOT, "data", "discovered_components.json"), "w"), indent=1)
    print("generations mined", len({r["gen_id"] for r in out}), "component rows", len(out), "auto-queued", sum(len(v) for v in disc.values()))

def run(args):
    if not (api.ENV.get("EBAY_APP_ID") and api.ENV.get("EBAY_CERT_ID")):
        sys.exit("No eBay credentials: restore .env (EBAY_APP_ID, EBAY_CERT_ID) in the project root, then re-run. Nothing was requested.")
    budget = args.max_calls
    spent = 0
    def take():
        nonlocal spent
        if spent >= budget: return False
        spent += 1; return True
    for r in gen_rows():
        gid = r["gen_id"]
        if a1(gid, True) is None:
            if not take(): break
            try: a1(gid, False)
            except Exception as e: print("ERR A1", gid, e); continue
        for c in small_cats(a1(gid, True)):
            if a2(gid, c["categoryId"], True) is None:
                if not take(): break
                try: a2(gid, c["categoryId"], False)
                except Exception as e: print("ERR A2", gid, e)
        print("A", r["priority_rank"], gid, "spent", spent, flush=True)
    for sid, comp, gl, compat, why in GA.SHARED:
        mk, md = compat.split("|"); g0 = GA_by.get(gl[0]); cs = f"Year:{(g0['y0'] + g0['y1']) // 2 if g0 else 2010};Make:{mk};Model:{md}"
        spec = C.COMPONENTS[comp]; qq = spec["q"][0] if isinstance(spec["q"], list) else spec["q"]
        for cond in ("USED", "NEW"):
            if api.ebay_search(qq, condition=cond, compat=cs, cache_only=True) is None and take():
                try: api.ebay_search(qq, condition=cond, compat=cs)
                except Exception as e: print("ERR B", sid, e)
    print("discovery spent", spent, "of", budget)
    mine()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true"); ap.add_argument("--run", action="store_true"); ap.add_argument("--mine", action="store_true")
    ap.add_argument("--max-calls", type=int, default=1500)
    a = ap.parse_args()
    if a.run: run(a)
    elif a.mine: mine()
    else: plan(a)
