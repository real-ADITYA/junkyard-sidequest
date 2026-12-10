"""Operational audit of the sold-verified shortlist + first-trip purchasing plan. 0 API calls.

Packaging sizes/weights, removal steps and defect notes are field estimates (typical OEM part + box), not measurements:
weigh and measure each part at home before listing, and record actuals in data/my_ledger.csv so ledger.py can correct them.
Outputs: data/operational_audit.csv, data/first_trip_plan.csv, reports/first_trip_plan.md"""
import sys, os, csv, json, re, statistics, collections, datetime
sys.path.insert(0, os.path.dirname(__file__))
import relevance as REL
from analyze import econ, ship_cost, box_vol

BUDGET = 100.0; TAX = 0.06; ADMISSION = 1.0; MIN_NET_CONS = 15.0
# yard menu (data/chesterfield_price_list.csv): likely charge and worst case if the counter classifies it differently
P = {r["part_name"]: float(r["price_usd"]) for r in csv.DictReader(open("data/chesterfield_price_list.csv")) if re.match(r"^[\d.]+$", r["price_usd"] or "")}

# cid: box (in), packed lb, removal minutes, difficulty 1-5, test place, return risk, likely/worst yard item
OPS = {
 "HYU-AZERA-GENESIS|headlight": dict(box="28x18x14", lb=9, mins=30, diff=4, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10/12 mm sockets + extension, trim-clip tool, Phillips", ident="2006–11 Azera only (2012+ differs). HID units have a ballast box under the housing and fetch ~$310 vs ~$232 halogen.",
    steps="Open hood → remove radiator-support cover clips → remove the 10 mm bolts on top of the lamp → pull the wheel-well liner back and remove the fascia-to-fender bolt → ease the fascia corner out → slide lamp forward, unplug.",
    inspect="Every mounting tab intact; lens clear (no haze/yellowing); no moisture or cracks; adjuster gears intact; note side and HID/halogen.",
    defects="Broken tabs, hazed lens, condensation, wrong side/variant. Big box = expensive return shipping."),
 "MAZ-CX9-1|third_brake": dict(box="50x16x10", lb=12, mins=30, diff=4, test="home", risk="med", yard=("SPOILER/AIR DAM", "SPOILER/AIR DAM"),
    tools="10 mm socket + extension, trim tool, Phillips, pick", ident="Rear roof/liftgate spoiler with the LED brake light built in (2007–15 CX-9). Sold as the whole painted spoiler: note paint code.",
    steps="Open liftgate → pop off the upper liftgate trim panel → unplug the lamp (and washer hose if routed through) → remove the 10 mm nuts from inside → release clips and lift spoiler off.",
    inspect="Paint/clear coat condition, no cracked studs, all LED segments light (home), washer nozzle present.",
    defects="Paint damage, cracked mounting studs, dead LED segment, colour mismatch."),
 "FOR-ESERIES|cupholder": dict(box="16x12x8", lb=2.5, mins=8, diff=1, test="yard", risk="low", yard=("CUPHOLDER", "CONSOLE"),
    tools="Phillips, 7/10 mm sockets", ident="Front center console / cup-holder tray sitting on the engine cover between the front seats, 1997–2014 vans (gray or tan). 1992–96 vans differ.",
    steps="Open the tray lid/bins → remove the screws/bolts holding the tray to the engine cover (inside the bins and around the base) → lift off.",
    inspect="Cup arms and lid open/close and latch; no cracks in base or hinge; clean (no sticky spills).",
    defects="Broken cup arms or lid hinge, cracked base, stains. Counter may charge the $19 CONSOLE price."),
 "LIN-MKZ-MKS-MKX|headlight": dict(box="30x16x14", lb=10, mins=30, diff=4, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10 mm socket + extension, trim tool, T25", ident="MKS (2009–12 and 2013–16 differ) or MKT. Almost all sold units are HID/xenon (~$232); halogen sells for far less.",
    steps="Open hood → remove the upper radiator cover → remove the lamp's top bolts → pull the fender liner back for the lower bolt → release the fascia clip → slide lamp out, unplug lamp and leveling/AFS connectors.",
    inspect="Tabs, lens clarity, moisture, AFS/leveling motor connector intact, ballast present.",
    defects="Broken tabs, haze, failed AFS motor, missing ballast."),
 "TOY-SIENNA-XL30|slide_motor": dict(box="14x10x8", lb=6, mins=40, diff=4, test="home", risk="med", yard=("POWER SLIDING DOOR MOTOR", "POWER SLIDING DOOR MOTOR"),
    tools="Trim tools, 10/12 mm sockets + extension, T30", ident="Motor/cable-drum unit behind the 3rd-row quarter trim; label 426605-10200 or -10210 (left and right differ).",
    steps="Remove 3rd-row side trim (clips + seat-belt anchor bolt) → unplug motor → release the cables → remove the 10 mm mounting bolts → lift out.",
    inspect="Cables not frayed, drum turns, clutch clicks; 12 V test both directions at home.",
    defects="Worn clutch, stripped gears, frayed cables."),
 "TOY-PRIUS-XW20|mfd": dict(box="14x10x6", lb=3, mins=10, diff=2, test="home", risk="med", yard=("RADIO & HEATER CONTROL", "RADIO & HEATER CONTROL"),
    tools="Trim tool, 10 mm socket + extension", ident="Touch screen in the top of the dash, 2004–09 Prius. Label on the back: 86110-47081 (no nav), 47230 / 47220 (nav variants sell higher).",
    steps="Pull up the upper center dash trim around the screen (clips) → remove the 4 bolts → tilt the display out → unplug the connectors.",
    inspect="Glass not cracked or scratched; no delamination; mounting tabs intact; record part number.",
    defects="Dead or flickering backlight, touch not responding, black screen. The menu may price it as a radio/heater control ($46)."),
 "VW-BEETLE-1|glove_box": dict(box="22x12x10", lb=5, mins=15, diff=2, test="yard", risk="low", yard=("GLOVE BOX ASSEM", "GLOVE BOX ASSEM"),
    tools="T25/T20 Torx, trim tool", ident="Complete glove-box assembly, 1998–2010 New Beetle; note colour (black/gray/tan) and AUX-jack version.",
    steps="Open the glove box → remove the Torx screws along the top edge inside and along the underside → unplug the lamp → pull the assembly out.",
    inspect="Handle and latch work (the classic failure is a broken handle); lid opens smoothly; hinge pins intact; no cracks.",
    defects="Broken handle/latch, broken damper, cracked hinge, colour mismatch. Oversized box."),
 "TOY-HIGHLANDER-XU20|hvac_control": dict(box="12x8x6", lb=1.5, mins=15, diff=2, test="home", risk="med", yard=("HEATER CONTROL-ELECTRONIC", "RADIO & HEATER CONTROL"),
    tools="Trim tool, 10 mm socket, Phillips", ident="Digital/automatic panel has an LCD temperature display and an AUTO button (84010-48082, -48250: sells ~$244). Manual has three knobs (84010-48091: ~$127, $15 on the menu).",
    steps="Pull the center trim bezel around the radio (clips; check for screws under the lower edge) → remove the 4 screws holding the radio/climate stack → unplug → take ONLY the climate panel off the bezel (screws on the back) so it isn't priced as radio + control.",
    inspect="Buttons click, no worn graphics, no cracked display lens; at home 12 V bench: display and backlight on.",
    defects="Missing LCD segments, dead backlight, sticky buttons."),
 "TOY-SIENNA-XL20|slide_motor": dict(box="14x10x8", lb=6, mins=40, diff=4, test="home", risk="med", yard=("POWER SLIDING DOOR MOTOR", "POWER SLIDING DOOR MOTOR"),
    tools="Trim tools, 10/12 mm sockets + extension", ident="2004–10 Sienna power-slide motor behind the rear quarter trim; label 426605-10060 (dealer catalog 85620-08053).",
    steps="Remove the rear quarter trim → unplug → release cables → remove the 10 mm bolts → lift out.",
    inspect="Cables, drum and clutch; 12 V test at home.", defects="Worn clutch, cable damage."),
 "TOY-TACOMA-N200|cluster": dict(box="14x10x6", lb=3, mins=10, diff=2, test="home", risk="med", yard=("INSTRUMENT CLUSTER REG.", "INSTRUMENT CLUSTER DIG."),
    tools="Phillips, 10 mm, trim tool", ident="2005–15 Tacoma cluster; 4-cyl vs V6 and A/T vs M/T faces differ — read the face.",
    steps="Pull the cluster bezel (clips + 2 screws) → remove the 4 cluster screws → unplug → lift out.",
    inspect="Face and needles intact, no cracked lens; photograph the label. Odometer shows only on bench power: disclose mileage.",
    defects="Dead gauge, dim display, mileage disputes."),
 "HON-PILOT-2|console_lid": dict(box="16x12x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="Phillips, 10 mm", ident="2009–15 Pilot center console armrest lid; note colour (gray/beige/black).",
    steps="Open the lid → remove the hinge screws/bolts (usually 3–4) → lift off.",
    inspect="Latch catches, hinge tight, vinyl/leather not torn or cracked; clean.",
    defects="Torn vinyl, broken latch, colour mismatch."),
 "TOY-TACOMA-N140|cluster": dict(box="14x10x6", lb=3, mins=10, diff=2, test="home", risk="med", yard=("INSTRUMENT CLUSTER REG.", "INSTRUMENT CLUSTER DIG."),
    tools="Phillips, 10 mm, trim tool", ident="1995–04 Tacoma cluster; with/without tach, MPH, A/T vs M/T — read the face.",
    steps="Remove the cluster bezel (screws/clips) → 4 cluster screws → unplug → out.",
    inspect="Lens, needles, odometer wheels/LCD; photo the label.", defects="Dead gauge, mileage disputes."),
 "GM-LAMBDA|amp": dict(box="12x10x6", lb=3, mins=15, diff=3, test="none", risk="med-high", yard=("RADIO FACTORY AMP", "RADIO FACTORY AMP"),
    tools="10 mm socket, trim tool", ident="Black finned Bose box with two connectors (Acadia/Traverse/Enclave/Outlook with Bose). Label 25994310 / 25796753 / 25811051. Search under the front seats and behind the cargo-area side trim.",
    steps="Find the Bose amp → unplug both connectors → remove the 10 mm mounting nuts → out.",
    inspect="Connectors and pins clean (no corrosion), case not cracked; record the label number.",
    defects="Cannot be bench-tested easily, and GM lists programming as required: list as 'may require programming'."),
 "LEX-ES-XV40|headlight": dict(box="28x16x14", lb=9, mins=40, diff=5, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10 mm socket, trim tools, Phillips", ident="2007–12 ES350; HID (~$172) vs halogen (~$120).",
    steps="Usually requires removing the front bumper cover (clips/screws at top, wheel wells and underneath) → 3 lamp bolts → out.",
    inspect="Tabs, haze, moisture, ballast.", defects="Broken tabs, haze, moisture."),
 "MIT-ECLIPSE-4|third_brake": dict(box="54x14x8", lb=10, mins=25, diff=3, test="home", risk="med", yard=("SPOILER/AIR DAM", "SPOILER/AIR DAM"),
    tools="10 mm socket + extension, trim tool", ident="2006–12 Eclipse rear deck spoiler with built-in brake light; note paint colour.",
    steps="Open trunk/hatch → remove inner trim → unplug lamp → remove the nuts from inside → lift off.",
    inspect="Paint, studs, light works.", defects="Paint damage, cracked studs."),
 "JEEP-WK2|headlight": dict(box="30x18x14", lb=10, mins=25, diff=3, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10 mm socket, trim tool", ident="2011–13 lamps differ from 2014–21. HID units sell far above halogen (~$76).",
    steps="Remove the grille (clips) → remove the lamp bolts → release the lower bracket → out.",
    inspect="Tabs, haze, moisture, ballast.", defects="Broken tabs, haze, halogen priced as HID."),
 "FOR-SD-1|overhead_console": dict(box="16x10x6", lb=2, mins=5, diff=1, test="yard", risk="low", yard=("OVERHEAD CONSOLE", "OVERHEAD CONSOLE"),
    tools="Phillips/T20, trim tool", ident="1999–07 Super Duty overhead console (with or without the trip-computer/compass display); part # 3C3T-10D898-AC seen on sold units.",
    steps="Open the storage doors → remove the screw(s) inside → pull the rear edge down to release the clips → unplug.",
    inspect="Doors latch; lenses and hinges uncracked; headliner tabs intact; at home 12 V map lights/display.",
    defects="Broken door hinge, cracked lens, sun-faded plastic."),
 "FOR-SD-1|cluster": dict(box="16x10x6", lb=3, mins=10, diff=2, test="home", risk="med", yard=("INSTRUMENT CLUSTER REG.", "INSTRUMENT CLUSTER DIG."),
    tools="T20/Phillips, trim tool", ident="1999–07 Super Duty cluster; gas vs diesel (tach scale) and 4x4 versions differ.",
    steps="Pull the cluster bezel → remove the cluster screws → unplug → out.",
    inspect="Lens, needles; record the part number; disclose mileage.", defects="Dead gauges, odometer, mileage disputes."),
 "GM-GMT900|console_lid": dict(box="16x12x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="T30 Torx/Phillips", ident="2007–13 Silverado/Sierra (bucket-seat floor console) lid; colour (ebony/titanium/cashmere).",
    steps="Open lid → remove hinge screws → lift off.", inspect="Latch, hinge, vinyl.", defects="Torn vinyl, broken latch."),
 "RAM-BR|console_lid": dict(box="18x14x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="Phillips, 10 mm", ident="1994–01 Ram center console lid; colour.", steps="Open lid → hinge screws → off.",
    inspect="Latch, hinge, vinyl.", defects="Cracked hinge, torn vinyl."),
 "RAM-DR|console_lid": dict(box="18x14x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="Phillips, 10 mm", ident="2002–08 Ram center console (or 40/20/40 armrest) lid; colour.", steps="Open lid → hinge screws → off.",
    inspect="Latch, hinge, vinyl.", defects="Cracked hinge, torn vinyl."),
 "TOY-COROLLA-OLD|tail_light": dict(box="22x12x8", lb=4, mins=10, diff=2, test="yard", risk="med", yard=("TAIL LAMP", "TAIL LAMP"),
    tools="10 mm, 8 mm, trim tool", ident="1988–92 and 1993–97 lamps differ; sedan vs wagon differ.",
    steps="Open trunk → pull back the trunk trim → remove the 10 mm nuts → pull the lamp out, unplug.",
    inspect="No cracks; old plastic is brittle; gasket present.", defects="Cracks in old lenses, faded red."),
 "CHR-LD|console_lid": dict(box="16x12x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="T25/T30 Torx", ident="2011–14 Charger/300 armrest lid; colour.", steps="Open lid → hinge screws → off.",
    inspect="Latch, hinge, vinyl/leather.", defects="Torn vinyl."),
 "GM-MALIBU-9|headlight": dict(box="28x16x12", lb=8, mins=30, diff=4, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10 mm, T25, trim tool", ident="2016–18 vs 2019–22 differ; almost all sold units are halogen.",
    steps="Remove the upper radiator cover → lamp bolts → partially release the fascia → out.",
    inspect="Tabs, haze, moisture.", defects="Broken tabs."),
 "GM-GMT900-SUV|console_lid": dict(box="16x12x6", lb=3, mins=5, diff=1, test="yard", risk="low", yard=("CONSOLE COVER", "ARMREST"),
    tools="T30 Torx/Phillips", ident="2007–14 Tahoe/Yukon floor console lid; colour.", steps="Open lid → hinge screws → off.",
    inspect="Latch, hinge, vinyl.", defects="Torn vinyl, broken latch."),
 "ACU-TL-4|headlight": dict(box="30x16x14", lb=10, mins=45, diff=5, test="home", risk="med-high", yard=("HEADLAMP COMPOSITE", "HEADLAMP COMPOSITE"),
    tools="10 mm, trim tools", ident="2009–14 TL; HID (~$151).", steps="Front bumper cover must come off → lamp bolts → out.",
    inspect="Tabs, haze, moisture.", defects="Broken tabs, haze."),
}
TESTW = {"yard": 3, "home": 2, "none": 1}; RISKW = {"low": 3, "low-med": 2.5, "med": 2, "med-high": 1, "high": 0}
OEMW = re.compile(r"\b(oem|genuine|factory|original)\b", re.I); DMG = re.compile(r"\b(crack|cracked|broken|as is|damaged|needs|parts only|chip|scratch)", re.I)
TESTED = re.compile(r"\btested\b", re.I)

def price(item, fallback):
    return P.get(item, fallback)

SL = list(csv.DictReader(open("data/first_trip_shortlist.csv")))
SPN = collections.defaultdict(list)
for r in csv.DictReader(open("data/sold_part_numbers.csv")): SPN[r["cid"]].append(f'{r["part_number"]} (×{r["sold_listings"]}, ~${float(r["median_delivered"]):.0f})')
VER = {r["cid"]: r for r in csv.DictReader(open("data/oem_verification.csv"))}
EV = {r["cid"]: r for r in csv.DictReader(open("data/evidence_priority.csv"))}
SOLD = collections.defaultdict(list)
for r in csv.DictReader(open("data/compsapi_sold_items.csv")):
    if r["kept"] == "True": SOLD[r["cid"]].append(r)
OBS = {r["cid"]: r for r in csv.DictReader(open("data/compsapi_observations.csv"))}
INV = {(v["store"], v["row"], v["year"], v["model"]): v for v in csv.DictReader(open("data/junkyard_inventory.csv"))}

def span(t):
    ys = REL.years_in(t); return set(range(min(ys), max(ys) + 1)) if ys else set()

rows = []
for s in SL:
    cid = s["cid"]
    if cid not in OPS: print(f"skipped {cid}: no packaging/removal entry in OPS yet"); continue
    o = OPS[cid]
    donors = []
    for d in [x for x in s["donors"].split(" | ") if x]:
        loc, rest = d.split(": "); store = "Fort Lee" if loc.startswith("Fort Lee") else loc.split(" ")[0]
        row = loc[len(store) + 1:]; yr, mdl = rest.split(" ")[0], " ".join(rest.split(" ")[1:-1])
        donors.append(dict(store=store, row=row, year=int(yr), model=mdl, color=rest.split(" ")[-1]))
    sales = SOLD[cid]
    cover = collections.Counter(y for t in sales for y in span(t["title"]))
    donors_ok = [d for d in donors if cover.get(d["year"], 0) >= 2]          # sold titles actually cover this donor's year
    dy = {d["year"] for d in donors_ok}
    comp = [t for t in sales if span(t["title"]) & dy] or sales              # comparable = covers a donor's year
    ps = sorted(float(t["delivered_price"]) for t in comp)
    q = lambda a: ps[min(len(ps) - 1, int(a * (len(ps) - 1)))]
    win = float(OBS[cid]["window_days"]); n = len(comp)
    per30 = n / win * 30; active = float(EV[cid]["used_n"] or 0)
    likely = price(o["yard"][0], float(s["yard_price"] or 0)); worst = price(o["yard"][1], likely)
    spec = dict(box=o["box"], lb=o["lb"], mins=o["mins"], risk=o["risk"] if o["risk"] in ("low", "low-med", "med", "med-high", "high") else "med")
    ec = econ(q(0.25), spec, worst); er = econ(statistics.median(ps), spec, likely)
    ship, dimw = ship_cost(o["lb"], o["box"])
    maxpay = round(worst + (ec["net"] - MIN_NET_CONS) / (1 + TAX), 2)
    oem = sum(bool(OEMW.search(t["title"])) for t in comp) / n; dmg = sum(bool(DMG.search(t["title"])) for t in comp) / n
    tst = sum(bool(TESTED.search(t["title"])) for t in comp) / n
    near = sorted(comp, key=lambda t: abs(float(t["delivered_price"]) - statistics.median(ps)))[:2]
    r = dict(cid=cid, vehicle=f'{s["make"]} {s["donor_models"] or s["model"]}', years=s["years"], part=s["component_name"].split(" (")[0],
             donors_all=len(donors), donors_matching_years=len(donors_ok), donor_list=donors_ok,
             obs_sold_listings=n, obs_window_days=win, obs_per_30d=round(per30, 1), extrap_90d=round(n / win * 90), units_ceiling=sum(int(t["units_sold"] or 1) for t in comp),
             sold_p25=round(q(0.25), 2), sold_median=round(statistics.median(ps), 2), sold_p75=round(q(0.75), 2), active_used=active,
             months_supply=round(active / per30, 1) if per30 else None, pct_oem_words=round(oem * 100), pct_damage_words=round(dmg * 100), pct_tested=round(tst * 100),
             box=o["box"], packed_lb=o["lb"], dim_wt=dimw, ship_label=ship, removal_min=o["mins"], difficulty=o["diff"], tools=o["tools"], test_where=o["test"],
             return_risk=o["risk"], yard_item=o["yard"][0], yard_likely=likely, yard_worst=worst, net_conservative=ec["net"], net_median=er["net"],
             max_pay=maxpay, ident=o["ident"], steps=o["steps"], inspect=o["inspect"], defects=o["defects"], part_numbers="; ".join(SPN.get(cid, [])[:4]) or "none repeated in sold titles: read the label",
             pn_check=(VER[cid]["status"] + ": " + VER[cid]["finding"]) if cid in VER else "seller titles only (not catalog-checked)",
             ref_photos=" | ".join(t["image"] for t in near if t.get("image")), ref_listings=" | ".join(t["url"].split("?")[0] for t in near))
    # comparability verdict
    r["comparable"] = ("good" if oem >= .5 and dmg <= .15 else "mixed" if dmg <= .3 else "weak") + f" ({r['pct_oem_words']}% OEM-labelled, {r['pct_damage_words']}% mention damage)"
    rows.append(r)

# ---- scores and rankings ----
def nz(x, lo, hi): return max(0, min(1, (x - lo) / (hi - lo)))
for r in rows:
    r["s_remove"] = round(1 - nz(r["difficulty"] * 10 + r["removal_min"], 15, 95), 2)
    r["s_ship"] = round(1 - nz(r["ship_label"] + box_vol(r["box"]) / 400, 8, 60), 2)
    r["s_test"] = TESTW[r["test_where"]] / 3; r["s_return"] = RISKW[r["return_risk"]] / 3
    r["s_consistency"] = round(nz(r["obs_sold_listings"], 10, 120) * 0.5 + nz(r["obs_per_30d"], 5, 100) * 0.5, 2)
    r["beginner"] = round(100 * (0.25 * r["s_remove"] + 0.2 * r["s_test"] + 0.2 * r["s_return"] + 0.2 * r["s_ship"] + 0.15 * r["s_consistency"]) * (1 if r["net_conservative"] >= MIN_NET_CONS else 0.5))
RANK = {
 "beginner": sorted(rows, key=lambda r: (-r["beginner"], -r["net_conservative"])),
 "fastest": sorted(rows, key=lambda r: -r["obs_per_30d"]),
 "profit": sorted(rows, key=lambda r: -r["net_conservative"]),
 "removal": sorted(rows, key=lambda r: (r["difficulty"], r["removal_min"])),
 "shipping": sorted(rows, key=lambda r: (r["ship_label"], box_vol(r["box"]))),
 "gaps": sorted([r for r in rows if r["months_supply"] is not None], key=lambda r: (r["months_supply"], -r["obs_per_30d"])),
}

# ---- trip plan: one yard (one admission), diversified, worst-case prices within budget ----
def fits(r):   # small, easy, low-risk, still pays when it sells low
    return (r["net_conservative"] >= MIN_NET_CONS and r["difficulty"] < 4 and r["return_risk"] != "med-high"
            and max(float(x) for x in r["box"].split("x")) <= 30 and r["ship_label"] <= 25)
def plan_for(stores):
    spend = ADMISSION * len(stores); picks = []; per_part = collections.Counter()
    for r in RANK["beginner"]:
        if not fits(r): continue
        ds = sorted([d for d in r["donor_list"] if d["store"] in stores],
                    key=lambda d: -datetime.datetime.strptime(INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {}).get("set_date", "1/1/2000"), "%m/%d/%Y").timestamp())
        if not ds or per_part[r["part"]] >= 2: continue
        cost = r["yard_worst"] * (1 + TAX)
        if spend + cost > BUDGET: continue
        spend += cost; per_part[r["part"]] += 1; picks.append((r, ds))
    return picks, spend
options = []
for st in (["Richmond"], ["Southside"], ["Fort Lee"], ["Richmond", "Southside"]):
    pk, sp = plan_for(st); options.append((sum(r["net_conservative"] for r, _ in pk), st, pk, sp))
options.sort(key=lambda x: -x[0])
best = next(o for o in options if len(o[1]) == 1)
if options[0][0] > best[0] * 1.2: best = options[0]          # a second yard only if it adds >20% conservative net
net_total, stores, picks, spend = best

with open("data/operational_audit.csv", "w", newline="") as f:
    keys = [k for k in rows[0] if k != "donor_list"] + ["donors"]
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
    for r in rows: w.writerow({**{k: v for k, v in r.items() if k != "donor_list"}, "donors": " | ".join(f'{d["store"]} {d["row"]}: {d["year"]} {d["model"]} {d["color"]}' for d in r["donor_list"])})
with open("data/first_trip_plan.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order", "cid", "vehicle", "part", "yard", "row", "donor", "set_date", "vin", "backups", "yard_price_likely", "yard_price_worst", "max_pay", "net_conservative", "net_median", "removal_min", "test_where"])
    for i, (r, ds) in enumerate(picks, 1):
        d = ds[0]; v = INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {})
        w.writerow([i, r["cid"], r["vehicle"], r["part"], d["store"], d["row"], f'{d["year"]} {d["model"]} {d["color"]}', v.get("set_date", ""), v.get("vin", ""),
                    "; ".join(f'{b["row"]}: {b["year"]} {b["model"]} {b["color"]}' for b in ds[1:3]), r["yard_likely"], r["yard_worst"], r["max_pay"], r["net_conservative"], r["net_median"], r["removal_min"], r["test_where"]])
json.dump(dict(stores=stores, spend_worst_case=round(spend, 2), items=len(picks), net_conservative_total=round(net_total, 2),
               net_median_total=round(sum(r["net_median"] for r, _ in picks), 2), options=[dict(stores=o[1], items=len(o[2]), net=round(o[0], 2)) for o in options]),
          open("data/first_trip_summary.json", "w"), indent=1)
print(json.load(open("data/first_trip_summary.json")))
for r, ds in picks: print(f'{r["part"][:28]:28} {r["vehicle"][:26]:26} worst ${r["yard_worst"]:5.2f} max ${r["max_pay"]:6.2f} cons ${r["net_conservative"]:6.2f} med ${r["net_median"]:6.2f} -> {ds[0]["store"]} {ds[0]["row"]} {ds[0]["year"]} {ds[0]["model"]}')

# ---- add-ons: only if the counter charges the likely (lower) prices, in this order ----
chosen = {r["cid"] for r, _ in picks}; per_part = collections.Counter(r["part"] for r, _ in picks)
likely_spend = ADMISSION * len(stores) + sum(r["yard_likely"] * (1 + TAX) for r, _ in picks)
addons = []
for r in RANK["beginner"]:
    if r["cid"] in chosen or not fits(r) or per_part[r["part"]] >= 2: continue
    ds = [d for d in r["donor_list"] if d["store"] in stores]
    if ds: addons.append((r, ds)); per_part[r["part"]] += 1
    if len(addons) == 3: break

with open("data/first_trip_plan.csv", "a", newline="") as f:
    w = csv.writer(f)
    for i, (r, ds) in enumerate(addons, 1):
        d = ds[0]; v = INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {})
        w.writerow([f"A{i}", r["cid"], r["vehicle"], r["part"], d["store"], d["row"], f'{d["year"]} {d["model"]} {d["color"]}', v.get("set_date", ""), v.get("vin", ""),
                    "; ".join(f'{b["row"]}: {b["year"]} {b["model"]} {b["color"]}' for b in ds[1:3]), r["yard_likely"], r["yard_worst"], r["max_pay"], r["net_conservative"], r["net_median"], r["removal_min"], r["test_where"]])

# ---- ledger: pre-fill planned purchases (never overwrite real rows) ----
LEDGER = "data/my_ledger.csv"
LCOLS = ["trip_id", "status", "cid", "part", "yard", "row", "donor", "donor_vin", "oem_part_number", "variant_side_color", "purchase_date", "yard_price_paid",
         "tax_paid", "admission_share", "tested_result", "condition_notes", "packed_lb_actual", "box_actual", "list_date", "list_price", "sold_date",
         "sale_price", "shipping_charged", "label_cost", "ebay_fees", "promoted_fee", "supplies_cost", "returned", "return_reason", "refund_amount", "notes"]
trip_id = "T1"
PREFILLED = {"trip_id", "status", "cid", "part", "yard", "row", "donor", "donor_vin"}
def touched(r):   # you bought it, or typed anything into a column the plan doesn't fill (including columns you added)
    return r["status"] not in ("planned", "add-on") or any((v or "").strip() for k, v in r.items() if k not in PREFILLED)
existing = list(csv.DictReader(open(LEDGER))) if os.path.exists(LEDGER) else []
mine = [r for r in existing if r["trip_id"] == trip_id]
if not any(touched(r) for r in mine):   # trip not started: (re)write its plan rows from today's plan; other trips' rows stay as they are
    out = [r for r in existing if r["trip_id"] != trip_id]
    for r, ds in picks + addons:
        d = ds[0]; v = INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {})
        out.append(dict(trip_id=trip_id, status="planned" if (r, ds) in picks else "add-on", cid=r["cid"], part=r["part"], yard=d["store"],
                        row=d["row"], donor=f'{d["year"]} {d["model"]} {d["color"]}', donor_vin=v.get("vin", "")))
    cols = LCOLS + [k for k in (existing[0] if existing else {}) if k not in LCOLS]
    with open(LEDGER + ".tmp", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, restval=""); w.writeheader(); w.writerows(out)
    os.replace(LEDGER + ".tmp", LEDGER)   # all or nothing: a failed write never leaves a half-empty ledger

# ---- printable plan ----
m = lambda x: f"${x:,.2f}" if isinstance(x, (int, float)) else x
def tab(rs, cols, heads):
    out = "| " + " | ".join(heads) + " |\n|" + "---|" * len(heads) + "\n"
    for i, r in enumerate(rs, 1): out += "| " + " | ".join(str(c(r, i)) for c in cols) + " |\n"
    return out
S = f"""# First Trip Plan — {', '.join(stores)} yard

Built {datetime.date.today().isoformat()} from cached sold data (CompsAPI, last 90 days), the Chesterfield inventory of {open('data/junkyard_inventory.csv').readline() and list(csv.DictReader(open('data/junkyard_inventory.csv')))[0]['retrieved'][:10]} and the yard menu. No new API calls.
**Re-run `sh scripts/refresh.sh` the morning of the trip**: cars get crushed and parts get pulled.

## The plan
- **One yard, one $1 admission.** {', '.join(stores)} has every planned part; adding a second yard added less than 20% conservative net.
- **Budget:** {m(spend)} worst case including 6% tax and admission, if every part is charged at the higher menu line. At the likely menu prices it's about {m(likely_spend)}, leaving room for the add-ons below.
- **Expected net from the {len(picks)} planned parts:** {m(net_total)} conservative (each sells at the 25th-percentile sold price); {m(sum(r['net_median'] for r, _ in picks))} at the median sold price.
  - Both are after eBay fees (13.6% + $0.40), free-shipping label, packaging, a returns reserve, $2.50 per-part overhead and the yard price.
  - They don't count your time.
- **One of each part, never two copies.** At most two console lids, from different vehicles.

| # | Part | Donor (freshest) | Row | Set in yard | Menu price (likely / worst) | **Max pay** | Net (conservative / median) | Removal | Test |
|---|---|---|---|---|---|---|---|---|---|
"""
for i, (r, ds) in enumerate(picks, 1):
    d = ds[0]; v = INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {})
    S += f'| {i} | {r["part"]} — {r["vehicle"]} | {d["year"]} {d["model"]} {d["color"].title()} | {d["row"]} | {v.get("set_date","")} | {m(r["yard_likely"])} / {m(r["yard_worst"])} | **{m(r["max_pay"])}** | {m(r["net_conservative"])} / {m(r["net_median"])} | {r["removal_min"]} min | {r["test_where"]} |\n'
S += "\n**Add-ons, only if the planned parts rang up at the likely prices (in this order):**\n"
for r, ds in addons:
    d = ds[0]; S += f'- {r["part"]} — {r["vehicle"]}: {d["year"]} {d["model"]} {d["color"].title()}, row {d["row"]}. Menu {m(r["yard_likely"])}, max pay {m(r["max_pay"])}, net {m(r["net_conservative"])} conservative.\n'
S += """
**Max pay** is the highest counter price at which the part still nets ≥ $15 when it sells at the 25th-percentile sold price. If the counter rings higher, leave the part.

## Pull cards
"""
for i, (r, ds) in enumerate(picks + addons, 1):
    d = ds[0]; v = INV.get((d["store"], d["row"], str(d["year"]), d["model"]), {})
    S += f"""
### {i}. {r["part"]} — {r["vehicle"]} ({r["years"]}){" · ADD-ON" if (r, ds) in addons else ""}
- **Donor:** {d["year"]} {d["model"]} {d["color"].title()}, {d["store"]} row **{d["row"]}**, set {v.get("set_date","?")}, VIN {v.get("vin","?")}. Yard photo (link expires about a day after the scrape): {v.get("photo1","")[:0] or "open the vehicle in Chesterfield's inventory search"}.
- **Backups:** {"; ".join(f'{b["year"]} {b["model"]} {b["color"].title()} row {b["row"]}' for b in ds[1:4]) or "none at this yard"}
- **Identify:** {r["ident"]}
- **What the sold ones look like:** {" · ".join(f"[sold example {k}]({u})" for k, u in enumerate(r["ref_listings"].split(" | "), 1) if u)} (photos: {" · ".join(f"[img {k}]({u})" for k, u in enumerate(r["ref_photos"].split(" | "), 1) if u)})
- **Part numbers seen on sold units:** {r["part_numbers"]}. {r["pn_check"]}
- **Tools:** {r["tools"]} · about {r["removal_min"]} min
- **Remove:** {r["steps"]}
- **Inspect before paying:** {r["inspect"]}
- **Common defects and return causes:** {r["defects"]}
- **Photograph in the yard:** the part in the car, the label/part number, the donor's VIN plate (driver door jamb or dash) and the colour/trim code.
- **Money:** menu {m(r["yard_likely"])} (worst {m(r["yard_worst"])}), **max pay {m(r["max_pay"])}**. Sold p25/median/p75 {m(r["sold_p25"])} / {m(r["sold_median"])} / {m(r["sold_p75"])} delivered. Net {m(r["net_conservative"])} conservative, {m(r["net_median"])} at median. Ship estimate {r["box"]} in, {r["packed_lb"]} lb → {m(r["ship_label"])}.
- **List at:** about {m(round(r["sold_median"] * 1.05))} with free shipping and Best Offer on. Title: years + make + model + part + side/colour + part number + "OEM".
"""
S += """
## Rankings (all 26 sold-validated parts)
*Observed* = comparable sold listings actually seen (title years cover a donor in the yard) in the window shown. *Extrapolated* scales that to 90 days. *Conservative net* uses the 25th-percentile sold price, the worst-case menu price and the packed-box shipping estimate.

"""
def rk(title, key, cols, heads, n=10):
    return f"### {title}\n" + tab(RANK[key][:n], cols, heads) + "\n"
V = lambda r, i: f'{r["part"]} — {r["vehicle"]}'
S += rk("1. Best beginner-friendly", "beginner", [lambda r, i: i, V, lambda r, i: r["beginner"], lambda r, i: f'{r["difficulty"]}/5, {r["removal_min"]} min', lambda r, i: r["test_where"], lambda r, i: r["return_risk"], lambda r, i: m(r["ship_label"]), lambda r, i: m(r["net_conservative"])],
        ["#", "Part", "Score", "Removal", "Test at", "Return risk", "Label", "Cons. net"])
S += rk("2. Fastest-selling", "fastest", [lambda r, i: i, V, lambda r, i: f'{r["obs_sold_listings"]} in {r["obs_window_days"]:.0f} d', lambda r, i: r["obs_per_30d"], lambda r, i: r["extrap_90d"], lambda r, i: r["units_ceiling"], lambda r, i: m(r["sold_median"])],
        ["#", "Part", "Observed", "Per 30 d", "Extrapolated 90 d", "Units (ceiling)", "Median"])
S += rk("3. Highest conservative profit", "profit", [lambda r, i: i, V, lambda r, i: m(r["net_conservative"]), lambda r, i: m(r["net_median"]), lambda r, i: m(r["sold_p25"]), lambda r, i: m(r["ship_label"]), lambda r, i: r["box"]],
        ["#", "Part", "Cons. net", "Net @ median", "Sold p25", "Label", "Box"])
S += rk("4. Easiest to remove", "removal", [lambda r, i: i, V, lambda r, i: f'{r["difficulty"]}/5', lambda r, i: r["removal_min"], lambda r, i: r["tools"]],
        ["#", "Part", "Difficulty", "Minutes", "Tools"])
S += rk("5. Smallest and easiest to ship", "shipping", [lambda r, i: i, V, lambda r, i: r["box"], lambda r, i: r["packed_lb"], lambda r, i: r["dim_wt"], lambda r, i: m(r["ship_label"])],
        ["#", "Part", "Box (in)", "Packed lb", "Billable lb", "Label est."])
S += rk("6. Strongest demonstrated market gaps", "gaps", [lambda r, i: i, V, lambda r, i: r["months_supply"], lambda r, i: r["obs_per_30d"], lambda r, i: int(r["active_used"]), lambda r, i: m(r["net_conservative"])],
        ["#", "Part", "Months of supply", "Sold per 30 d", "Active used", "Cons. net"])
S += """### Audit flags
- **Headlights don't belong on a first trip.** They are a 28–30 in box (~$52 label at our conservative rate, dimensional weight). Most need bumper or grille work, they can only be tested at home, and they're the top return category. At the 25th-percentile sold price, the WK2, Malibu, ES and TL headlights clear $2 or less (some lose money) and the Azera clears ~$13.
- **Spoiler brake lights (CX-9, Eclipse) sell well but ship in a 50+ inch box.** Leave them until you have a box source and a label rate.
- **Thin evidence:** the 1988–97 Corolla tail light has only 9 comparable sales. The Tacoma cluster rests on 16, with one donor each.
- **Amplifier:** GM lists the Lambda Bose amp as programming-required, and it can't be tested in the yard. It has big volume but is not a beginner item.
- **Comparability:** most sold titles are explicit used-OEM pulls, and under 5% mention damage. The *mixed* rows (F-250 parts, Azera/MKS lamps, Corolla) have fewer "OEM" titles but were spot-checked as pulled parts. Rebuilt, reprogrammed and replica listings were excluded.
- **Observed vs extrapolated:** busy searches (Prius, Highlander, Super Duty cluster, WK2) filled CompsAPI's 240-sale page in 12–22 days, so the 90-day figures are scaled up. The *observed* column is the hard number.
- **Sizes and weights are estimates**, not measurements. Weigh and measure each part at home, record it in the ledger, then buy the label.

## Recording every purchase and sale (this is what improves the system)
`data/my_ledger.csv` already has one row per planned part (status `planned` / `add-on`). For each part:
1. **At the counter:** status → `bought`. Fill in purchase_date, yard_price_paid, tax_paid, admission_share ($1 ÷ parts bought), oem_part_number, variant_side_color and condition_notes. If you leave a part, set status `skipped` and say why in notes.
2. **At home:** tested_result (pass/fail/what), packed_lb_actual, box_actual.
3. **When listed:** status → `listed`; list_date and list_price.
4. **When sold:** status → `sold`. Fill sold_date and sale_price (item price) plus shipping_charged (0 if free). From the eBay order, record label_cost, ebay_fees (final value + per-order) and promoted_fee, plus supplies_cost (box, tape, bubble).
5. **Returns:** returned=Y, return_reason, refund_amount; status `returned`, or `relisted` if you relist it.

Then run `python3 scripts/ledger.py`. It prints realized profit, days to sell, sell-through and return rate, and compares your actual fees, labels and weights with the model's assumptions. It writes `data/my_results_by_part.csv`, and `evidence.py` uses those results: a part you've sold twice at a loss is demoted (`PASS (own sales)`), and your own sale prices appear next to the market data.
"""
open("reports/first_trip_plan.md", "w").write(S)
print("plan written:", len(picks), "items +", len(addons), "add-ons")
