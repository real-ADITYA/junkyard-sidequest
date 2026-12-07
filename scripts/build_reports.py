"""Generate Markdown reports A-K from the datasets. 0 API calls."""
import csv, collections, json, os, sys, statistics, datetime
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C

D = lambda p: list(csv.DictReader(open(p)))
sc = D("data/opportunity_scores.csv"); gens = D("data/vehicles_generations.csv"); comp = D("data/competitors.csv")
veh = D("data/yard_shopping_list_by_vehicle.csv"); inv = D("data/junkyard_inventory.csv"); log = D("data/api_request_log.csv")
sv = D("data/search_volume.csv"); pns = {r["cid"]: r["top_part_numbers_by_title_frequency"] for r in D("data/oem_part_numbers.csv")}
A = json.load(open("data/assumptions.json"))
COVM = D("data/coverage_matrix.csv")
os.makedirs("reports", exist_ok=True)
f2 = lambda x: "—" if x in ("", "None", None) else (f"${float(x):,.0f}" if float(x) >= 100 else f"${float(x):,.2f}")
pct = lambda x: "—" if x in ("", "None", None) else f"{float(x)*100:.0f}%"
def table(rows, cols, heads):
    s = "| " + " | ".join(heads) + " |\n|" + "---|" * len(heads) + "\n"
    for r in rows: s += "| " + " | ".join(str(c(r)) if callable(c) else str(r.get(c, "")) for c in cols) + " |\n"
    return s
EVS = json.load(open("data/evidence_summary.json")) if os.path.exists("data/evidence_summary.json") else {}
EVP = {r["cid"]: r for r in D("data/evidence_priority.csv")} if os.path.exists("data/evidence_priority.csv") else {}
BANNER = (f"> **Evidence status (read first):** prices in Reports A–E and G are eBay **asking** prices (Browse API, 2026-12-07) unless marked sold. "
          f"Actual sales (CompsAPI, last 90 days) now cover **{EVS.get('with_sold_data', 0)} of {EVS.get('candidates', 0)} candidates**. Sold medians ran "
          f"**{(1 - EVS.get('sold_vs_ask_median_ratio', 1)) * 100:.0f}% below asking** at the median, and only {EVS.get('ask_conditional_buys_confirmed', 0)} of "
          f"{EVS.get('ask_conditional_buys_tested', 0)} asking-price CONDITIONAL BUYs passed on sold data. **Only Report K's sold-verified list is BUY**; every other "
          "rating is a hypothesis until sold data confirms it.\n")
nz = lambda r: float(r["net_real"]) if r["net_real"] not in ("", "None") else -999
viable = [r for r in sc if r["classification"] != "SKIP"]
top100 = sorted([r for r in sc if r["classification"] == "CONDITIONAL BUY"], key=lambda r: -float(r["score"])) + \
         sorted([r for r in sc if r["classification"] == "RESEARCH REQUIRED"], key=lambda r: -float(r["score"]))
top100 = top100[:100]

# ---------------- Report A ----------------
s = "# Report A — Popular Vehicle Market Intelligence\n\n" + BANNER + "\n"
s += ("Ranking blends (a) realistic net profit available per donor from CONDITIONAL BUY parts, (b) the best single component score, and (c) how many of that "
      "generation sit in Chesterfield's three yards today. Popularity reasoning is qualitative (US sales history / longevity), not a measured registration count.\n\n")
ga = [g for g in gens if int(g["chesterfield_count_2026_12_07"] or 0) > 0 or int(g["components_tested"]) > 0]
s += f"All {len(ga)} generations that are in the yard today or have market data. Generations with nothing tested yet show their research status instead of a rating.\n\n"
s += table(ga, ["gen_id", lambda r: f'{r["make"]} {r["model"]}', "years", "segment", "why", lambda r: f'{r["components_tested"]}/{r["components_planned"]}', "conditional_buys", "best_components",
                       lambda r: f2(r["net_per_donor_real"]), "chesterfield_count_2026_12_07", lambda r: r["opportunity_rating"] if int(r["components_tested"]) else ("none: all parts screened out (loss in discovery sample)" if r["research_status"].startswith("RESEARCHED") else "not yet researched"), "research_status"],
           ["Gen", "Vehicle", "Years", "Segment", "Why it matters / failure patterns", "Parts tested/planned", "Cond. buys", "Best parts (realistic net each)", "Net/donor", "In yard now", "Rating", "Research status"])
COV = json.load(open("data/coverage_summary.json"))
LFL = COV["segment_like_for_like"]
s += f"""
## Patterns across vehicles
> **Coverage:** the first pass covered {COV['legacy_generations_defined']} hand-picked generations, and only {COV['vehicles_in_researched_generations']} of {COV['vehicles']} yard vehicles ({COV['pct_vehicles_researched']}%). The expanded research has market data for {COV['candidates_tested']} candidates on {COV['defined_generations_present']} generations, covering **{COV['vehicles_by_status_now'].get('RESEARCHED', 0) + COV['vehicles_by_status_now'].get('PARTIAL', 0)} of {COV['vehicles']} yard vehicles** (the rest: {COV['vehicles_by_status_now'].get('QUEUED', 0)} queued, {COV['vehicles_by_status_now'].get('LONG TAIL', 0)} long-tail). See **Report J** for the full audit.

1. **Per vehicle, trucks and body-on-frame SUVs yield more, but by less than the first pass implied.** Across {COV['candidates_tested']} tested candidates on {COV['defined_generations_present']} generations, trucks/SUVs convert {COV['segment_verdict']['truck_buy_rate_like_for_like']*100:.0f}% of candidates to conditional buys versus {COV['segment_verdict']['car_buy_rate_at_truck_mix']*100:.0f}% for cars/CUVs/vans on the same component mix. A truck/SUV on the lot carries about ${COV['segment_verdict']['per_vehicle']['truck/SUV']['buy_net_per_yard_vehicle']:.0f} of buy-grade realistic net, against ${COV['segment_verdict']['per_vehicle']['car/CUV/van']['buy_net_per_yard_vehicle']:.0f} for a car.
2. **Cars hold the larger total pool and several of the best electronics.** They are {COV['segment_verdict']['per_vehicle']['car/CUV/van']['yard_vehicles']} of the yard vehicles with data (trucks/SUVs {COV['segment_verdict']['per_vehicle']['truck/SUV']['yard_vehicles']}). Uconnect radios, Prius displays, minivan sliding-door motors, factory amps and HID headlights are car/minivan wins. See Report J section 4.
3. **Flat yard pricing is your edge.** Chesterfield charges the same $7 for any sun visor and $8 for any console lid, so color- and trim-specific interior parts from vehicles whose owners pay up are the most profitable pulls *among those tested*.
4. **The yard mix doesn't match the researched mix.** The yard is mostly {', '.join(f'{k[1]} ({v})' for k, v in collections.Counter((i['make'], i['model']) for i in inv).most_common(6))}. Sentra, Focus, Cruze, Fusion 2013+, the Panther cars and GM S-10/Blazer had no research at all in the first pass. Report J ranks what to research next.
"""
open("reports/A_vehicle_market_intelligence.md", "w").write(s)

# ---------------- Report B ----------------
s = "# Report B — Top 100 Small OEM Components (ranked)\n\n" + BANNER
s += f"""
Rows 1–{sum(r['classification']=='CONDITIONAL BUY' for r in top100)} are CONDITIONAL BUY; the rest are RESEARCH REQUIRED (economics look viable but evidence is thin, or there's risk). **No row here is BUY**: these ratings use asking prices. Sold-verified BUYs are in Report K (the *Sold verdict* column shows where sold data exists).
Column notes: *Active* = used listings with EXACT fitment for that generation (sample capped at 200 per query). *Median ask* = median asking price of those listings.
*Exp. sale* = {A['sold_note']} *Aftermarket* = best-selling new substitute (lifetime units sold at its price). Net = after fees ({A['fvf_rate']*100:.1f}% FVF on item+ship+tax and ${A['per_order_fee']}/order), free-shipping label, packaging, return reserve, ${A['overhead_per_part']} visit overhead and 6% yard tax.
*Sold verdict* = result of actual eBay sales (CompsAPI, last 90 days) where checked: BUY, PASS (sold data) with the reason, or blank (not yet checked).

"""
s += table([dict(r, n=i) for i, r in enumerate(top100, 1)],
           ["n", lambda r: f'{r["make"]} {r["model"]} {r["years"]}', "component_name", lambda r: pns.get(r["cid"], "")[:60], "used_n", "used_sellers",
            lambda r: f2(r["used_median"]), lambda r: f2(r["exp_sale_real"]),
            lambda r: (f'{r["am_best_sold"]} sold @ {f2(r["am_best_price"])}' if r["am_best_sold"] not in ("0", "") else "none seen"), "aftermarket_pressure",
            lambda r: f2(r["yard_price"]), lambda r: f2(r["ship_est"]), lambda r: f'{f2(r["net_cons"])} / {f2(r["net_real"])} / {f2(r["net_opt"])}',
            lambda r: pct(r["roi_real"]), lambda r: f2(r["max_acq_price"]), "removal_min", "return_risk", "score", lambda r: r["confidence"].split(" (")[0], "classification",
            lambda r: (lambda e: "" if not e or e["evidence_verdict"] in ("NO SOLD DATA",) else (f'{e["evidence_verdict"]} (sold med {f2(e["sold_median"])})' if e.get("sold_median") else e["evidence_verdict"]))(EVP.get(r["cid"]))],
           ["#", "Vehicle", "Component", "OEM part # (title-mined, unverified)", "Active", "Sellers", "Median ask", "Exp. sale", "Aftermarket", "AM pressure",
            "Yard $", "Ship", "Net cons/real/opt", "ROI", "Max pay", "Min", "Return risk", "Score", "Confidence", "Class", "Sold verdict"])
s += "\nTools and test procedure for each component are in `data/components.csv` and Report F.\n"
# separate rankings
def rank(title, key, rows, n=25, rev=True):
    rr = sorted([r for r in rows if r.get(key) not in ("", "None")], key=lambda r: float(r[key]), reverse=rev)[:n]
    return f"\n## {title}\n\n" + table(rr, [lambda r: f'{r["make"]} {r["model"]} {r["years"]}', "component_name", lambda r: r[key], "classification"], ["Vehicle", "Component", key, "Class"])
s += rank("Ranking: sales-velocity proxy (sellers breadth + listing freshness + aftermarket demand)", "s_velocity_proxy", viable)
s += rank("Ranking: realistic net profit per unit", "net_real", viable)
s += rank("Ranking: supply-demand imbalance proxy", "s_imbalance_proxy", viable)
s += rank("Ranking: operational efficiency (realistic net per labor hour)", "profit_per_hr", viable)
s += rank("Ranking: profit per cubic foot of storage", "profit_per_cuft", viable)
open("reports/B_top100_components.md", "w").write(s)

# ---------------- Report C ----------------
gaps = [r for r in sc if r["classification"] != "SKIP" and int(r["used_n"]) <= 45 and nz(r) >= 20 and r["aftermarket_pressure"] != "HIGH"]
gaps.sort(key=lambda r: -float(r["score"]))
s = "# Report C — Undersupplied Market Opportunities\n\n" + BANNER
s += ("\nScreen: at most 45 EXACT-fit used listings nationwide, realistic net of $20 or more, and no proven cheap aftermarket substitute. "
      "**Low supply isn't demand.** Each item says what would invalidate it, and every one needs a sold-history check before you buy a second unit.\n\n")
s += table(gaps[:25], [lambda r: f'{r["make"]} {r["model"]} {r["years"]}', "component_name", "used_n", "used_sellers", lambda r: f2(r["used_median"]),
                       lambda r: f2(r["net_real"]), "aftermarket_pressure", lambda r: r["am_best_sold"], "confidence"],
           ["Vehicle", "Component", "Active (exact fit)", "Sellers", "Median ask", "Net (real)", "AM pressure", "AM units sold", "Confidence"])
s += """
## Narratives for the strongest gaps

**Toyota Tacoma 2005-15: OEM jack/tool kit, glove box, HVAC panel, overhead console.** Tacomas hold their value and owners keep repairing them. The jack kits go missing (often never replaced after a flat), and the glove box hinge/latch and HVAC knobs wear out. Supply is thin (29 jack-kit listings, 54 glove boxes) and concentrated in a few recyclers (butlerautorecycling lists several at $150–240). *Invalidates it:* sold comps far below $100, or a yard that has already pulled the kit (check under the rear seat or behind the cab).

**Jeep Wrangler TJ 1997-06: center console lid.** Only 13 exact-fit listings, $170 median ask. Old TJ consoles crack and fade, and enthusiasts pay for clean OEM. *Invalidates it:* the asks may be stale (TJ listings run long), so confirm with 1-year sold data. No TJs are in the yard today.

**Ford Super Duty 2008-16 / F-150 2015-20: console lids (especially King Ranch and Platinum leather).** Trim-color-specific parts with $150 median asks. Aftermarket only exists as wraps and covers, except one $604 complete King Ranch console that has sold 198 units, which shows buyers pay a lot to restore those trims. *Invalidates it:* worn leather. Only clean lids sell.

**Honda Element 2003-11: sun visor.** The vehicle is discontinued but has a cult following, and supply is 19 listings at an $86 median ask. *Invalidates it:* faded or torn fabric. Only 2 Elements are in the yard.

**Toyota Sienna 2011-20: sliding door exterior handle.** 36 listings at a $100 median ask. Handles break from daily use and must match the paint. Aftermarket units are unpainted. *Invalidates it:* the paint code you pull might not be in demand. List with the paint code.

**Camry 2012-14: center console lid (and the 2015-17 lid, which likely interchanges; verify).** 30 listings, no proven aftermarket substitute seen in the sample. *Invalidates it:* the 12-17 aftermarket "leather lid" listings (Report B shows 692+ units sold for one listing) may compete if they fit. Check before you scale.

**Mazda MX-5 NC 2006-15: sun visors and master switch.** An enthusiast car with low-volume supply. Even new OEM visors sell ($88, 268 units on one listing), so buyers pay for OEM. None in the yard today. Set a Wishlist alert.

**Lexus GX470 2003-09: master switch and visors.** A 24-listing switch market at a $90 median ask. A new aftermarket switch ($63, 662 units sold on one listing) proves heavy failure demand and sets a ceiling of about $95.

**Honda CR-V 2002-06: picnic table.** A known collectible-ish accessory. Only 8 listings at a $140 median ask, but it's bulky (~$34+ to ship). One CR-V of that generation is in the yard. Sold check required.

## Opportunity types (from the data)
- **High-volume / heavy competition:** master window switches for Camry, Accord, Civic, Altima, Silverado and F-150 (hundreds of listings each; oemusedautoparts alone lists ~800 switches). These are SKIP at yard price + fees unless the vehicle is premium.
- **Undersupplied:** the table above.
- **High-margin:** console lids and overhead consoles from trucks and SUVs ($8–10 yard cost against $70–150 asks).
- **Cross-compatible:** Ford master switch 7L2T-14540-AAW / 9E5T-14540-AAW appear across Edge, Escape, Expedition, Explorer, Fusion, Mustang and Ranger titles, and GM 20945224 / 20917598 across GMT900 trucks, SUVs, Lambda and Equinox (Report H interchangeability). That broadens the buyer pool, but trim-level connector and auto-up differences drive fitment returns.
- **Overlooked:** OEM jack/tool kits, picnic tables, spare covers and auto-dim mirrors are rarely pulled by part-pullers looking for mechanical parts.
"""
open("reports/C_undersupplied_opportunities.md", "w").write(s)

# ---------------- Report D ----------------
s = "# Report D — Competitor Intelligence\n\n" + BANNER
s += ("\nBuilt from 76k+ active used listings returned across all candidate searches (2026-12-07). *Listings in sample* is how many of a seller's listings matched "
      "our candidate searches. It isn't their total store size and **isn't sales**. Feedback score is cumulative and isn't recent product-level sales.\n\n")
s += table(comp[:30], ["seller", "feedback_score", "listings_in_sample", "candidates_covered", lambda r: f2(r["median_price"]), lambda r: pct(r["free_ship_share"]),
                       "median_listing_age_days", lambda r: pct(r["pct_titles_with_part_number"]), lambda r: pct(r["pct_titles_oem"]), lambda r: pct(r["pct_titles_with_color"]),
                       "top_components", "top_make_prefixes"],
           ["Seller", "Feedback", "Listings (sample)", "Candidates", "Median price", "Free ship", "Median age (d)", "Titles w/ part #", "Titles 'OEM'", "Titles w/ color", "Top components", "Top makes"])
s += """
## What the data says about strategies
- **Volume recyclers** (oemusedautoparts, partshunter203, carpartmall, premier_parts_warehouse, dmw_resale) list thousands of switches and visors at $20–45 with free shipping and young listings (median age 4–50 days). They're dismantlers running inventory software. Don't try to beat them on commodity switches for common sedans.
- **Premium-priced recyclers** (butlerautorecycling, aaaautoparts, abcrecycling.inc, mta-auto-parts) ask 2–3x more ($66–$94 medians) with condition banners ("⚠️WORN⚠️", "OEM OE WTY"). mta-auto-parts' listings are old (median ~350 days), which suggests over-pricing and slow turnover. Use their asks as ceilings, not targets.
- **Specialists:** baseline4x4 has 503 Jeep-only listings and puts color in 66% of titles. Make- and enthusiast-focused stores show color/trim in titles far more often than volume recyclers do.
- **Weak points you can exploit:**
  1. **Part numbers are rarely in titles** (0–20% for most big sellers; godhasblessed3 at 40% is the exception). Put the OEM number plus the interchange numbers in the title and item specifics.
  2. **Color/trim is missing from most volume titles** (~0–21%). For visors, lids and overhead consoles, color is what the buyer searches for.
  3. **Photos and condition grading** are templated at the big shops. A one-person seller can show the exact latch, hinge and fabric close-ups.
  4. **Some sellers don't offer free shipping** (okautopartsms, seabreezeautopartsllc, godhasblessed3: 0–2%). Free shipping helps placement on low-weight items.
- **Replicable by one person:** pick 3–4 vehicle families (Toyota trucks/SUVs, Ford trucks, Ram, Jeep). Stock color-specific interior parts, list with part number + color + trim, and match the recyclers' free-shipping norm.
- **Not observable via API:** sell-through per seller, seller-level sold counts, and returns. Terapeak's "Sellers" tab can show top sellers by sold units for each search (Report I).
"""
open("reports/D_competitor_intelligence.md", "w").write(s)

# ---------------- Report E ----------------
retr = inv[0]["retrieved"] if inv else ""
v2 = [v for v in veh if int(v["n_targets"]) > 0]
s = f"# Report E — Live Junkyard Shopping List (Chesterfield Auto Parts)\n\nInventory retrieved **{retr}** from the public inventory search ({len(inv)} vehicles: " + \
    ", ".join(f"{k} {v}" for k, v in collections.Counter(i['store'] for i in inv).items()) + ").\n\n" + BANNER
if os.path.exists("data/first_trip_shortlist.csv"):
    import taxonomy as TX
    SLx = D("data/first_trip_shortlist.csv"); bykey = collections.defaultdict(list)
    for r in SLx:
        for dn in r["donors"].split(" | "):
            if dn: bykey[dn.split(": ")[0] + "|" + dn.split(": ")[1].split(" ")[0] + "|" + " ".join(dn.split(": ")[1].split(" ")[1:])].append(r)
    dons = []
    for v in inv:
        hits = bykey.get(f'{v["store"]} {v["row"]}|{v["year"]}|{v["model"]} {v["color"].title()}', [])
        if hits: dons.append((sum(float(h["net_at_sold"]) for h in hits), v, hits))
    dons.sort(key=lambda x: -x[0])
    s += ("\n## Sold-verified donors (start here)\nVehicles carrying at least one Report K part (sold-verified BUY). *Net at sold* adds each part's net at its 90-day sold median, "
          "before any interior-survival discount. Asking-price targets for the same cars are in the list further down.\n\n"
          "| Yard | Row | Vehicle | Color | Set | Sold-verified parts | Net at sold |\n|---|---|---|---|---|---|---|\n")
    for tot, v, hits in dons[:40]:
        s += f'| {v["store"]} | {v["row"]} | {v["year"]} {v["make"].title()} {v["model"]} | {v["color"].title()} | {v.get("set_date","")} | ' + "; ".join(h["component_name"].split(" (")[0] for h in hits) + f" | ${tot:,.0f} |\n"
    s += "\n## All targets (asking-price based)\n"
s += ("\n**Yard facts:** $1 admission plus a waiver, 16+, closed-toe shoes, bring your own tools, no jacks or torches (cars are already on stands). Entry closes 30 min before close. "
      "Hours M–Th 9–5, F–Su 8–5. Fixed menu pricing (same price for any make). 30-day cash-back guarantee with optional 60/90-day. Price match. "
      "Richmond 5111 Old Midlothian Tpke · Southside 12910 Genito Rd, Midlothian · Fort Lee 4855 Puddledock Rd, Prince George.\n\n"
      "**Survival assumption:** a vehicle set 0–7 days ago keeps ~85% of these interior parts, 8–21 days ~65%, 22–60 days ~45%, older ~25%. That's an estimate, not measured. "
      "Vehicle availability doesn't guarantee the part is still there. Photos on the site expire after ~24h, so open the inventory search with the VIN to see current photos.\n\n")
for store in ["Richmond", "Southside", "Fort Lee"]:
    L = [v for v in v2 if v["store"] == store][:20]
    s += f"\n## {store} — top {len(L)} donor vehicles\n\n"
    s += table(L, ["priority", "row", lambda r: f'{r["year"]} {r["make"]} {r["model"]}', "color", "set_date", "days_in_yard", "vin", "targets",
                   lambda r: f2(r["total_net_real"]), lambda r: f2(r["expected_net_after_survival"]), "removal_minutes", "research_items"],
               ["Pri", "Row", "Vehicle", "Color", "Set", "Days", "VIN", "Pull (sell / net / max pay / yard $)", "Net if all present", "Net × survival", "Removal min", "Also check (research)"])
s += "\nFull lists: `data/yard_shopping_list_by_vehicle.csv` (one row per donor) and `data/yard_shopping_list_by_part.csv` (one row per part line).\n"
open("reports/E_live_shopping_list.md", "w").write(s)

# ---------------- Report G ----------------
cbs = [r for r in sc if r["classification"] == "CONDITIONAL BUY"]
avg_real = statistics.median([float(r["net_real"]) for r in cbs])
s = "# Report G — Business Economics & Launch Strategy\n\n" + BANNER
s += f"""
## Unit economics (median CONDITIONAL BUY part)
Median realistic net per sold unit across the {len(cbs)} conditional buys is **{f2(avg_real)}**. Yard cost per part is usually $7–$15 (+6% tax), so **capital is not the constraint. Time and sell-through are.**

## Startup costs (one-time, estimates)
| Item | Est. cost |
|---|---|
| Hand tools: trim-tool set, Torx T10–T50, 1/4" & 3/8" socket sets (7–19 mm), stubby/long screwdrivers, pick set, needle-nose, flashlight/headlamp, gloves, small bag | $120–200 (many people already own most of this) |
| Testing: digital multimeter, 12V bench supply or jump-pack with clips, alligator leads, CR2032 cells | $40–70 |
| Cleaning: interior cleaner, microfiber, soft brush, Magic Eraser, plastic restorer | $25 |
| Shipping: postal scale, tape gun, boxes (8×6×4, 12×8×6, 18×8×4, 16×12×6), bubble wrap, labels/printer (or eBay QR drop-off) | $60–120 |
| Photo: light box or white board, phone tripod | $25–40 |
| Storage: 4–6 labeled bins + wire shelf | $60–120 |
| **Total** | **≈ $330–575** |

## Initial inventory budget
**$150–250** across 15–25 parts covers 2–3 yard visits at Chesterfield's flat prices. **Max capital per component:** 1 unit until you have one sale or three sold comps in Terapeak, then up to 2–3 units for parts with ≥5 sold in 90 days. Don't hold more than 10% of inventory in any one part number.

## Monthly projections (assumptions stated)
| Scenario | Parts pulled / mo | Sell-through within 60 days | Avg net per sale | Monthly net (realized) | Hours / mo |
|---|---|---|---|---|---|
| Conservative | 20 | 40% | $25 | **$200** | ~16 |
| Realistic | 32 (4 visits × 8) | 60% | ${avg_real:.0f} | **${32*0.6*avg_real:,.0f}** | ~29 |
| Optimistic | 40 | 75% | $45 | **$1,350** | ~35 |

Hours = (removal ~8 min + processing {A['process_minutes']} min + walking {A['walk_minutes']} min) per part, plus ~2.5 h per visit for travel and check-in. Unsold parts aren't profit: they're inventory at cost.

## Break-even and targets
- Tool and supply payback at the realistic net: **~{int(450/avg_real)+1} sales**.
- To net $500 / $1,000 / $2,000 a month you need ~**{int(500/avg_real)+1} / {int(1000/avg_real)+1} / {int(2000/avg_real)+1}** sales a month at {f2(avg_real)} net each. At 60% sell-through that means pulling ~{int(500/avg_real/0.6)+1} / {int(1000/avg_real/0.6)+1} / {int(2000/avg_real/0.6)+1} parts a month.
- Estimated weekly time: **5–9 hours** at the realistic scenario.

## First 15–20 components to target (start here)
""" + table(sorted(cbs, key=lambda r: -float(r["score"]))[:20], [lambda r: f'{r["make"]} {r["model"]} {r["years"]}', "component_name", lambda r: f2(r["exp_sale_real"]), lambda r: f2(r["net_real"]), "removal_min", "aftermarket_pressure"],
                                                                     ["Vehicle", "Component", "Exp. sale", "Net (real)", "Min", "AM pressure"]) + """
## Inventory & capital rules
- **Test-then-scale:** first unit is a market test. If it sells within 30 days at ≥ realistic price, pull the next 2. If unsold at 45 days, cut the price 10%. At 60 days cut another 10% and turn on 2–4% Promoted Listings. At 90 days, price to the 25th-percentile active price or bundle/lot it. At 120 days, liquidate (lot sale or local).
- **Return reserve:** keep 5–8% of revenue in reserve (built into the net model by risk class).
- **Assemblies vs subcomponents:** sell console lids separately from consoles (lids are the failure point and ship small). Sell visors individually (L/R) and as pairs only if both are clean.
- **Opportunity cost:** a $70 part sitting 120 days ties up ~$10 of cash, so the real cost is shelf space and attention. Cap active SKUs at what fits your bins (≈60–100 small parts).
- **Reinvest:** spend from realized profit only. Re-run `scripts/analyze.py` monthly with your own sold data in `data/my_sales.csv` (add it) to re-weight targets.

## eBay policies & risk
- eBay's Money Back Guarantee lets buyers return "not as described" items, which includes wrong fitment. Set the compatibility table from the OEM part number, not just the donor vehicle. Offer 30-day returns (buyer-paid for remorse) to improve placement.
- Your constraints exclude airbags, clocksprings, seat belts (pretensioners) and steering-wheel controls that need airbag removal. Don't list items from those systems.
- Key fobs and modules that need programming are high-return-risk. The model classifies them RESEARCH or SKIP.
- Primary business risks: (1) asking-price data overstates realized prices, (2) cheap aftermarket substitutes cap used prices (console lids especially), (3) parts already pulled at the yard, (4) color/trim mismatch returns, (5) your time cost if sell-through is low.

## 30-day launch plan
- **Days 1–3:** Set up the eBay seller account and business policies (free shipping, 30-day returns). Buy tools and supplies. Run the Terapeak searches in Report I for the top 25 items and record sold counts in `data/manual_sold_observations.csv`. Set Chesterfield Wishlist text alerts for Tacoma, 4Runner, Wrangler, GX470/Lexus, F-150 2015+, Super Duty, Ram, Pilot, Sienna, Element and MX-5.
- **Days 4–7:** Visit 1, Fort Lee and Richmond (priority vehicles from Report E). Pull 8–10 parts. Photograph and list everything within 48 h.
- **Days 8–14:** Visit 2. Ship and log. Re-run `scripts/scrape_chesterfield.py` then `scripts/match_yard.py` before each visit.
- **Days 15–21:** Review views/watchers. Promote stale listings at 2–4%. Pull only parts with confirmed sold comps.
- **Days 22–30:** Run the CompsAPI script from a network where it's reachable (Report I). Update classifications and decide which 10 parts to scale.
"""
open("reports/G_business_economics.md", "w").write(s)

# ---------------- Report I ----------------
c = collections.Counter((r["api"], r["endpoint"], r["from_cache"]) for r in log)
live_browse = sum(v for (a, e, fc), v in c.items() if a == "ebay" and fc == "False" and e.startswith("browse"))
s = "# Report I — API Usage & Research Limitations\n\n"
s += "## Credentials and access discovered (2026-12-07)\n"
s += """| API | Access | Quota | Used for |
|---|---|---|---|
| eBay Browse `item_summary/search` (app token, client-credentials) | ✅ | 5,000/day (`buy.browse`) | Active listings, prices, fitment-filtered counts |
| eBay Browse `getItem` | ✅ | shares 5,000/day | `estimatedSoldQuantity` (lifetime, multi-qty listings only), return terms |
| eBay Browse `getItems` (bulk) | ❌ 403 Insufficient permissions | — | — |
| eBay Marketplace Insights (sold history) | ❌ not in keyset's rate-limit list | — | Would provide sold data; needs eBay approval |
| eBay `sell.research.product_insight` | listed (5,000/day) but needs a **user** token + likely limited-release approval; not tested | — | Possible Terapeak-equivalent |
| CompsAPI `GET /v1/sold` (sold listings, newest first, ≤240 per call, ≤3 years) | ✅ via `api.compsapi.com` (the API host has a valid certificate; only the marketing site `compsapi.com` is intercepted by the Fortinet firewall, and that was not bypassed). Auth: `X-API-Key`. `/v1/usage` and `/v1/health` are free. | 100/month, 10/min | Sold prices and velocity (Report K) |
| seodata.dev keyword volume | ✅ | 50/day, 500/month | 46 lookups (`data/search_volume.csv`) |
| RedditAPIs | ✅ key present | $0.50 credit | **0 calls used** (reserved; low value vs. cost) |
"""
s += f"\n## Calls consumed\n- eBay Browse live calls: **{live_browse}** (~{live_browse/50:.0f}% of one day's 5,000). Plus {sum(v for (a,e,fc),v in c.items() if a=='ebay' and fc=='True')} cache hits at zero cost.\n"
s += "- seodata: 46 keyword lookups (30 remaining today; ~480 this month).\n- CompsAPI: 57 of 100 were already used this month before this project made any call (per `/v1/usage`; not in our log). This project used **38** (`/v1/sold`, logged), leaving **5 in reserve**. RedditAPIs: 0.\n- Every call is logged in `data/api_request_log.csv` (no secrets). Raw responses are cached in `data/cache/` and reused automatically.\n"
COV = json.load(open("data/coverage_summary.json"))
s += f"""
## Coverage
- First pass: 99 hand-picked generations × 28 predetermined component types = **357 generation-component candidates** plus 14 cross-make searches. 371 evaluated, 76k+ active listings analyzed, 678 listings probed for lifetime sold quantity. Those 99 generations held only {COV['vehicles_in_researched_generations']} of {COV['vehicles']:,} yard vehicles ({COV['pct_vehicles_researched']}%).
- 2,300 Chesterfield vehicles scraped (all 3 yards).
- Expanded research (Report J): every yard vehicle mapped to a generation or long-tail bucket; market-led discovery ran for every defined generation, and every planned candidate is either tested or screened out. `python3 scripts/discover.py --plan` lists every request and whether the cache already answers it (`data/research_queue.csv`).
- Fitment noise: eBay's compatibility filter returns many listings for other vehicles (sellers attach broad fitment tables). `scripts/relevance.py` drops titles that name only a different model or only out-of-range years. Some noise remains where a title names no model.
"""
s += """
## Inaccessible / missing data
- **Sold prices and velocity:** available for 49 candidates (Report K). The other ~1,360 still rest on asking prices. A full CompsAPI page holds the newest 240 sales, so for busy searches the window is shorter than 90 days; velocity is scaled to the span actually covered.
- **Units vs listings:** a multi-quantity listing's `units_sold` can be its lifetime total, so velocity counts sold *listings* (a floor); units are kept as a ceiling.
- Accepted best-offer prices: not available (and shouldn't be treated as sold prices anyway).
- Exact OEM catalog fitment: part numbers are mined from seller titles. For the shortlist they come from **sold** titles (`data/sold_part_numbers.csv`); four were checked against dealer/GM catalogs (`data/oem_verification.csv`). Most remain seller-consistent but catalog-unverified.
- Return reasons, seasonal patterns: not measured.

## Assumptions (see `data/assumptions.json`)
""" + "\n".join(f"- **{k}**: {v}" for k, v in A.items()) + """

## How to get more sold data (prioritized)
1. **CompsAPI after the monthly reset:** `python3 scripts/compsapi_run.py --plan` shows the live quota (free call). `--run N` makes up to N uncached calls and never touches the 5-call reserve. Then run `--parse` and the rebuild chain. Nine second-wave queries are already planned, and `data/compsapi_next_plan.csv` ranks the next 90 candidates by value of information.
2. **eBay Seller Hub → Research → Product Research (Terapeak)**, free for sellers, no quota. `reports/terapeak_search_list.csv` gives the exact searches in priority order with the BUY threshold for each. Add one row per search to `data/manual_sold_observations.csv` (source=terapeak). `scripts/evidence.py` treats those rows exactly like CompsAPI rows.
3. **eBay Marketplace Insights API:** official sold history, but restricted; it needs eBay approval, which forum reports suggest is rarely granted to new apps.
4. **Re-score:** the rebuild order in `CLAUDE.md`. `evidence.py` promotes an item to BUY only when sold data shows ≥6 sold listings per 90 days, net ≥ $25 at the sold median, ROI ≥ 1 and ≤ 6 months of supply.

## Recommended future API refreshes
- Weekly: Chesterfield scrape (free) plus re-match.
- Monthly: re-run `validate.py` with `refresh=True` for the top 60 cids only (~120 Browse calls).
- Next research batch: run the queue in `data/research_queue.csv` (Report J) in priority order: discovery (A1/A2), shared-platform parts (B), then validation (C).

## Security note
API keys were pasted into chat and are stored only in `.env` (chmod 600, git-ignored). They aren't in logs, caches or reports. Rotate the CompsAPI key and the eBay cert ID: they were pasted into a chat.
"""
open("reports/I_api_usage_and_limitations.md", "w").write(s)

# The Terapeak list is written by scripts/evidence.py (priority = value of sold evidence). Never overwrite manual observations.
if not os.path.exists("data/manual_sold_observations.csv"):
    with open("data/manual_sold_observations.csv", "w", newline="") as f:
        csv.writer(f).writerow(["date", "cid", "source", "window_days", "units_sold", "avg_sold_price", "median_sold_price", "sell_through_pct", "active_listings", "sellers", "notes"])
print("reports written")

# ---------------- Report J: coverage audit ----------------
COVM = D("data/coverage_matrix.csv"); COV = json.load(open("data/coverage_summary.json"))
QS = json.load(open("data/research_queue_summary.json")) if os.path.exists("data/research_queue_summary.json") else None
bias = D("data/coverage_segment_bias.csv")
trk = {"truck-full", "truck-small", "suv"}
def mixadj():
    per = collections.defaultdict(lambda: {"t": [], "c": []})
    for r in bias:
        per[r["component"]]["t" if r["segment"] in trk else "c"].append(r)
    rows = []
    for comp, d in sorted(per.items()):
        if not d["t"] or not d["c"]: continue
        def agg(L):
            n = sum(int(x["n_gens_tested"]) for x in L)
            return n, sum(float(x["median_net_real"]) * int(x["n_gens_tested"]) for x in L) / n, sum(float(x["share_cond_buy"]) * int(x["n_gens_tested"]) for x in L) / n
        nt, mt, bt = agg(d["t"]); nc, mc, bc = agg(d["c"])
        rows.append(dict(component=C.COMPONENTS[comp]["name"], nt=nt, mt=mt, bt=bt, nc=nc, mc=mc, bc=bc))
    return rows
MA = mixadj()
eq_t = sum(r["bt"] for r in MA) / len(MA); eq_c = sum(r["bc"] for r in MA) / len(MA)
SV = COV["segment_verdict"]; PV = SV["per_vehicle"]
s = "# Report J — Research Coverage Audit\n\n"
s += f"""Audit date 2026-12-07. Built by `scripts/coverage_audit.py` and `scripts/discover.py --plan` from cached data only (0 API calls).
Full machine-readable versions: `data/coverage_matrix.csv` (one row per generation), `data/coverage_by_vehicle.csv` (one row per yard vehicle), `data/research_queue.csv` (every planned request).

## 1. How the first pass chose vehicles and components
- **Vehicles:** {COV['legacy_generations_defined']} generations were written by hand into `scripts/candidates.py` from general knowledge of US popularity and enthusiast demand ("#1 US car", "cult truck"...). They were **not derived from Chesterfield's inventory**: {COV['legacy_generations_without_yard_vehicles']} of the 99 have no vehicle in the yard today, while models such as Sentra ({sum(int(r['yard_total']) for r in COVM if r['gen_id'].startswith('NIS-SENTRA'))}), Focus ({sum(int(r['yard_total']) for r in COVM if r['gen_id'].startswith('FOR-FOCUS'))}) and Cruze ({sum(int(r['yard_total']) for r in COVM if r['gen_id'] == 'GM-CRUZE-1')}) were left out.
- **Components:** chosen from a **predetermined list of 28 component types** (master window switch, climate panel, console lid, visor, door handles, overhead console, etc.), assigned by hand, 2–11 per generation. Plus 14 cross-make searches (key fobs, auto-dim mirrors, center caps by brand). **None were discovered from market data**; eBay was only used to *validate* the list.
- **Consequence:** the list was weighted toward interior trim, which is where trucks/SUVs are strongest. Four types were tested only on trucks ({', '.join(C.COMPONENTS[c]['name'] for c in COV['truck_only_components'])}). Electronics and modules with well-known car failure patterns were never tested.
- **Generation-boundary errors found:** the Impreza entry ran 2008-2014 with 2011 fitment, but 2012-2014 Imprezas are a different generation (GJ/GP), so those 3 yard cars were matched to the wrong parts. VW "Mk5" (2005-2014) also merges Mk5 and Mk6. The new taxonomy splits both.

## 2. Answers to the audit questions
| Question | Answer |
|---|---|
| Vehicles scraped | **{COV['vehicles']}** (Richmond, Southside, Fort Lee), {COV['makes']} makes |
| Unique make/model strings | **{COV['make_model_strings']}** ({COV['make_model_normalised']} after merging "Grand Caravan." / "Grand Caravan") |
| Generations present in the yard | **{COV['generations_present']}**: {COV['defined_generations_present']} defined generations + {COV['long_tail_buckets']} long-tail buckets ({COV['long_tail_vehicles']} vehicles: classics, one-offs, odd years) |
| Generations researched in the first pass | **{COV['legacy_generations_defined']}** (371 candidates). Only **{COV['legacy_generations_with_yard_vehicles']}** of them have a vehicle in the yard. Mapped onto today's yard generations: {COV['first_pass_generations_by_status'].get('RESEARCHED', 0)} fully covered, {COV['first_pass_generations_by_status'].get('PARTIAL (some years outside researched range)', 0)} partly (some model years outside the researched range), {COV['first_pass_generations_by_status'].get('NOT RESEARCHED', 0)} not at all |
| Yard vehicles inside a researched generation and year range | **{COV['vehicles_in_researched_generations']} / {COV['vehicles']} ({COV['pct_vehicles_researched']}%)** |
| Candidates now planned | **{COV['candidates_planned']}** generation × component pairs across {len(C.GENERATIONS)} generations and {COV['expanded_component_types']} component types; **{COV['candidates_tested']}** have market data |
| Vehicles by status now | """ + ", ".join(f"{k} {v}" for k, v in COV["vehicles_by_status_now"].items()) + """ |

## 3. Coverage by manufacturer (first pass)
"""
s += table(COV["by_make"], ["make", "yard", "researched", lambda r: f'{r["pct"]}%'], ["Make", "In yard", "In a researched generation", "Coverage"])
s += "\nManufacturers with **zero** first-pass coverage: " + ", ".join(r["make"].title() for r in COV["by_make"] if r["researched"] == 0) + ". Under 25%: " + \
     ", ".join(f'{r["make"].title()} ({r["pct"]}%)' for r in COV["by_make"] if 0 < r["pct"] < 25) + ".\n"
s += f"""
## 4. Is "trucks and SUVs are the best opportunity" supported?
Like-for-like test on **all {sum(1 for r in D("data/opportunity_scores.csv") if r["gen_id"] in __import__("taxonomy").BY_ID)} tested candidates** (first pass + expansion), restricted to component types tested on **both** truck/SUV and car/CUV/van generations (removes the component-mix effect):

"""
s += table(MA, ["component", "nt", lambda r: f2(r["mt"]), lambda r: pct(r["bt"]), "nc", lambda r: f2(r["mc"]), lambda r: pct(r["bc"])],
           ["Component", "Truck/SUV gens", "Truck/SUV net (gen-weighted avg of segment medians)", "Truck/SUV buy rate", "Car/CUV/van gens", "Car/CUV/van net (same)", "Car/CUV/van buy rate"])
s += f"""
Equal-weighted across these {len(MA)} components (a component tested on one generation counts as much as one tested on thirty, so this overstates the gap; the mix-adjusted figure below is the better measure): truck/SUV buy rate **{eq_t*100:.0f}%** vs car/CUV/van **{eq_c*100:.0f}%**.

Mix-adjusted: on the truck/SUV component mix, trucks/SUVs convert **{SV['truck_buy_rate_like_for_like']*100:.0f}%** of candidates to conditional buys; cars/CUVs/vans with the *same* mix would convert **{SV['car_buy_rate_at_truck_mix']*100:.0f}%**. Of {SV['components_compared']} component types with ≥3 tested generations in each class, trucks/SUVs lead on {SV['leader_counts'].get('truck/SUV', 0)}, cars/CUVs/vans on {SV['leader_counts'].get('car/CUV/van', 0)}, tie on {SV['leader_counts'].get('tie', 0)} (`data/segment_comparison.csv`).

| Per yard vehicle | Truck/SUV | Car/CUV/van |
|---|---|---|
| Generations with market data | {PV['truck/SUV']['generations']} | {PV['car/CUV/van']['generations']} |
| Yard vehicles in those generations | {PV['truck/SUV']['yard_vehicles']} | {PV['car/CUV/van']['yard_vehicles']} |
| Conditional-buy candidates | {PV['truck/SUV']['buy_candidates']} | {PV['car/CUV/van']['buy_candidates']} |
| Conditional buys per generation | {PV['truck/SUV']['buys_per_generation']} | {PV['car/CUV/van']['buys_per_generation']} |
| Realistic net of buy-grade parts per yard vehicle | ${PV['truck/SUV']['buy_net_per_yard_vehicle']:.0f} | ${PV['car/CUV/van']['buy_net_per_yard_vehicle']:.0f} |
| Theoretical pool (net × vehicles on the lot, ignores demand limits) | ${PV['truck/SUV']['buy_net_pool']:,} | ${PV['car/CUV/van']['buy_net_pool']:,} |

**Verdict (now based on {COV['defined_generations_present']} generations and {COV['candidates_tested']} tested candidates, not the 99-generation shortlist):**
- **Per vehicle, trucks/SUVs are still better**: a truck/SUV on the lot carries about {PV['truck/SUV']['buy_net_per_yard_vehicle']/PV['car/CUV/van']['buy_net_per_yard_vehicle']:.1f}× the buy-grade net of a car, mostly because more of its interior parts (console lids, cupholders, visors, headrests, overhead consoles) clear the bar.
- **Per candidate, the edge is small**: {SV['truck_buy_rate_like_for_like']*100:.0f}% vs {SV['car_buy_rate_at_truck_mix']*100:.0f}% like-for-like, far narrower than the first pass suggested. The first pass's wider gap was partly selection bias: a truck-heavy, trim-heavy shortlist.
- **"Trucks/SUVs are *the* best opportunity" is not supported as stated.** Cars/CUVs/vans are about {PV['car/CUV/van']['yard_vehicles']/PV['truck/SUV']['yard_vehicles']:.0f}× as numerous in the yard, so they hold the larger total pool, and several of the highest-value finds are car/minivan parts: Uconnect 8.4 radios (Charger/300), Prius displays, Sienna/Odyssey sliding-door motors, factory amps and HID headlights.
- **Practical rule:** pull trucks/SUVs first for interior trim; pull cars and minivans for specific electronics and lighting that have their own demand.
- Caveat: every figure is active-listing asks, not sold prices (Report I). Module categories (ECM, ABS, BCM, TCM) mostly fail on programming risk and aftermarket pressure in both classes.

## 5. How the expanded research selects vehicles and components
1. **Every yard vehicle gets a generation** (`scripts/generations_all.py`, most-specific match; anything unmatched becomes an explicit long-tail bucket). Nothing is dropped silently.
2. **Priority score (0–100)**, no profitability prior: 35% yard availability (log of units), 20% estimated US installed-base tier (A >2M units sold … D <0.3M, order-of-magnitude estimate), 15% documented failure pattern, 15% neutral value prior (same for all, so no segment is favoured), 15% shared-platform parts.
3. **Components come from three sources, labelled in `origin`:** (a) the first-pass list, (b) **vehicle-specific failure-pattern hypotheses** per generation (e.g. Focus 2012-18 DPS6 TCM, Maxima/Murano/Rogue steering lock, Prius MFD, GMT800 cluster, Panther auto-climate, Uconnect 8.4), (c) **market-discovered components**: stage A pulls every used listing category and up to 800 used-listing titles per generation *with no keyword*, classifies them into {len(__import__('discover').TAXO)} part types, and auto-queues any type with ≥5 listings, ≥3 sellers and a realistic net ≥ $15 after fees, shipping and yard price. Types without a spec are reported as "discovered, needs spec".
4. **Shared parts** are queried once per platform group ({len(__import__('generations_all').SHARED)} groups, e.g. DPS6 TCM Focus+Fiesta, Nissan ESCL across 5 generations, GM 2003-06 truck/SUV clusters).

"""
DM = D("data/discovered_market.csv") if os.path.exists("data/discovered_market.csv") else []
SO = D("data/screened_out_by_discovery.csv") if os.path.exists("data/screened_out_by_discovery.csv") else []
if DM:
    agg = collections.defaultdict(lambda: dict(n=0, g=set(), meds=[], q=0, ns=0))
    for r in DM:
        a = agg[r["component"]]; a["n"] += int(r["listings_in_sample"]); a["g"].add(r["gen_id"]); a["meds"].append(float(r["median_ask"]))
        a["q"] += r["status"] == "NEW - auto-queued"; a["ns"] += r["status"] == "discovered, needs spec"
    rows = sorted(({"c": k, **v} for k, v in agg.items()), key=lambda r: -r["n"])
    name = lambda k: C.COMPONENTS[k]["name"] if k in C.COMPONENTS else k.replace("_", " ") + (" (no spec)" if k not in ("heavy", "mechanical", "unclassified") else "")
    s += f"""
## 5b. What discovery found (market-led, no keyword)
{len({r['gen_id'] for r in DM})} generations scanned: every used-listing category for each vehicle plus up to 800 used listings from its interior, ECU/wiring, lighting and A/C-heating categories. Titles were sorted into part types; **{sum(r['status'] == 'NEW - auto-queued' for r in DM)} new generation × part pairs passed the economic screen** (≥5 listings, ≥3 sellers, realistic net ≥ $15 at 85% of median ask after fees, shipping and yard price) and were queued for validation. {len(SO)} queued pairs were dropped because the discovery sample already showed a loss. Per-vehicle detail: `data/discovered_market.csv`; category counts: `data/discovered_categories.csv`.

"""
    s += table(rows[:40], [lambda r: name(r["c"]), "n", lambda r: len(r["g"]), lambda r: f2(statistics.median(r["meds"])), "q", "ns"],
               ["Part type (from titles)", "Used listings in sample", "Generations", "Median of gen medians", "New pairs queued", "Pairs needing a spec"])
    s += "\nTypes with no spec yet (fuse boxes, blower motors, other modules, storage trays, corner lamps, shifters) are recorded but not auto-validated; add a spec in `scripts/components_ext.py` to include them.\n"
s += """
## 6. Request plan (cache first)
"""
if QS:
    s += table([dict(stage=k, **v) for k, v in QS["stages"].items()], ["stage", "requests", "cached", "new_calls"], ["Stage", "Requests", "Already cached", "New eBay calls"])
    s += f"\n**Total new eBay calls: {QS['new_calls_total']}** plus {QS['sold_probe_estimate_calls']}. eBay Browse default quota is {QS['ebay_browse_default_daily_quota']:,}/day, so the whole plan fits in one day. Existing cache answers every first-pass request (0 calls).\n"
_log = [x for x in D("data/api_request_log.csv") if x["from_cache"] == "False"]
_lc = collections.Counter((x["endpoint"], x["http_status"]) for x in _log)
s += f"""
**Calls actually made (all live requests in `data/api_request_log.csv`, first pass + expansion):** Browse search {_lc[('browse/item_summary/search', '200')]:,} OK and {_lc[('browse/item_summary/search', '400')]} rejected (HTTP 400: {len({x['params'] for x in _log if x['http_status'] == '400'})} distinct queries using an unsupported filter, all from first-pass testing before 10:47; none from the expansion); single getItem {_lc[('browse/getItem', '200')]}; bulk getItems {_lc[('browse/getItems', '403')]} refused (HTTP 403: this keyset lacks the bulk-item scope). Every response is cached, so re-running the pipeline costs 0 calls.

**Still open:** sold-quantity probes for the new candidates. The bulk endpoint is refused, and single getItem calls share the 5,000/day Browse quota, so `python3 scripts/sold_probe.py 300 3` should run after the daily reset. `python3 scripts/sold_probe.py cached` rebuilds the probe file from cache at no cost.

"""
s += """## 7. Coverage matrix: every generation in the yard
Sorted by research priority. *Tested/planned* counts components with market data against components queued for that generation.

"""
s += table(COVM, ["priority_rank", "gen_id", lambda r: f'{r["make"]} {r["model"]}', "yard_years", "segment", "us_base_tier_est", "yard_total",
                  lambda r: f'{r["richmond"]}/{r["southside"]}/{r["fort_lee"]}', "first_pass_status", lambda r: f'{r["components_tested_now"]}/{r["components_planned"]}',
                  lambda r: r["legacy_best_net_real"] and f2(r["legacy_best_net_real"]), "components_queued", "priority_score"],
           ["Pri", "Gen", "Vehicle", "Yard years", "Segment", "US base", "Yard qty", "Rich/South/FtLee", "First pass", "Tested/planned", "Best net (1st pass)", "Queued components", "Score"])
open("reports/J_coverage_audit.md", "w").write(s)
print("J ok", len(COVM))

# ---------------- Report K: sales evidence + first-trip shortlist ----------------
if EVP:
    num = lambda x: float(x) if x not in ("", "None", None) else None
    SL = D("data/first_trip_shortlist.csv")
    SPN = collections.defaultdict(list)
    for r in D("data/sold_part_numbers.csv"): SPN[r["cid"]].append(f'{r["part_number"]} ×{r["sold_listings"]}')
    VER = {r["cid"]: r for r in D("data/oem_verification.csv")} if os.path.exists("data/oem_verification.csv") else {}

    ev = [r for r in EVP.values() if r.get("sold_source")]
    s = "# Report K — Sales Evidence and First-Trip Shortlist\n\n"
    s += f"""Generated {datetime.date.today().isoformat()} from cached data (0 API calls to rebuild). Sources: CompsAPI sold listings (`data/compsapi_sold_items.csv`), eBay Browse active listings, Chesterfield inventory.

## What changed
- **Sold data is now in hand.** CompsAPI's API host (`api.compsapi.com`) works from this network; only its marketing site is intercepted. The account had **43 of 100** monthly calls left (57 were used elsewhere before this project). This project spent **38** and kept **5 in reserve**.
- **38 calls answered {len(ev)} candidates.** Each call was a broad "model + part" sold search returning up to 240 sales. Sales were split between generations by their titles, so one call could serve several candidates (e.g. *Silverado console lid* → GMT800 and GMT900).
- **A BUY now needs sold evidence.** Rule: ≥{EVS['buy_rule']['min_units_90d']} sold listings per 90 days, net ≥ ${EVS['buy_rule']['min_net']:.0f} at the sold median (after fees, free shipping, packaging, returns reserve, overhead and yard price), ROI ≥ {EVS['buy_rule']['min_roi']:.0f} and ≤ {EVS['buy_rule']['max_months_supply']:.0f} months of supply. **{EVS['buy']} candidates pass; {EVS['pass_sold']} fail on sold data**; the other ~{EVS['candidates'] - EVS['with_sold_data']:,} remain unverified.

## How the 38 calls were allocated
Every one of the 1,410 candidates got a **value-of-evidence score** (`data/evidence_priority.csv`):

value = upside × availability × market depth × demonstrated demand × uncertainty × practicality

- **upside:** the average of the realistic and optimistic net at asking prices. Zero if even the full asking price loses money, because sold data can't rescue it.
- **availability:** how many donors are in the yard now.
- **market depth:** active used listings.
- **demonstrated demand:** units already sold on multi-quantity listings, new or used.
- **uncertainty:** lower if transactions were already seen.
- **practicality:** heavily discounted for programming-required or high-return-risk parts.

Queries were written by hand for the top of that ranking. The checks were sample titles, plus a filter keeping only parts in Chesterfield's yard today. Airbag-circuit parts (clocksprings) were excluded under the field-guide rule.

## How sold data was cleaned
- **Title match:** a sale counts only if its title names the model (or no other model) and at least one stated year falls inside the generation. It must also carry the part words and none of the excluded words (bezels, lenses, harnesses, "for parts").
- **Not yard pulls:** rebuilt, reprogrammed, remanufactured and replica ("For 2007…") listings are dropped. {sum(1 for r in D('data/compsapi_sold_items.csv') if r['kept']=='True')} of {sum(1 for _ in D('data/compsapi_sold_items.csv'))} sale-candidate pairs survived.
- **Yard years:** where enough sales exist, only titles whose years overlap the model years actually on the lot count (e.g. 2006–2011 Azeras, not 2012–17).
- **Velocity:** counts *sold listings* in the window. A multi-quantity listing's `units_sold` can be lifetime, so units are only an upper bound. For busy searches the newest 240 sales span fewer than 90 days; velocity is scaled to that span.
- **Price:** sale price plus buyer-paid shipping, i.e. the delivered price. The profit model ships free, so this is the comparable figure.
- **Spoilers:** CX-9, Eclipse and Trailblazer third brake lights sell as the whole liftgate spoiler. These are costed as a 50×16×10 in, 12 lb box at the yard's SPOILER/AIR DAM price ($19), with 25 minutes of removal.

## Calibration: asking vs sold
- **Sold vs asking:** the median sold price was **{EVS['sold_vs_ask_median_ratio']*100:.0f}% of the median asking price**. The earlier model assumed 85%.
- **Asking-price buys:** of the {EVS['ask_conditional_buys_tested']} CONDITIONAL BUYs checked, **{EVS['ask_conditional_buys_confirmed']} passed**. The rest were overstated by asking prices.
- **Biggest corrections:**
  - 2011–14 Charger radios: $540 ask → $96 sold for the yard's model years
  - 1999–2005 Accord climate controls
  - S-10 clusters
  - Sebring/Stratus climate controls
  - GMT800/900 window switches
  - Acura MDX/TSX headlights
- **Next step:** treat any unverified asking-price net below ~$40 as likely to fail once sold data arrives.

## First-trip shortlist: sold-verified BUYs ({len(SL)})
Ranked by net at the sold median, lightly weighted by velocity. *Sold/90d* = sold listings scaled to 90 days. *Supply* = active used listings ÷ monthly sold. Donors = matching vehicles in Chesterfield's three yards today.

"""
    s += table(SL, ["rank", lambda r: f'{r["make"]} {r["model"]} {r["years"]}', lambda r: r["component_name"].split(" (")[0], lambda r: f'{r["yard_units"]} ({r["donor_models"]})', lambda r: f2(r["yard_price"]) if r["cid"] not in {"MAZ-CX9-1|third_brake","MIT-ECLIPSE-4|third_brake","GM-GMT360|third_brake"} else "$19 (spoiler)",
                    lambda r: f'{float(r["sold_listings_90d"]):.0f}', lambda r: f2(r["sold_median_delivered"]), lambda r: f2(r["used_median_ask"]), "months_of_supply", lambda r: f2(r["net_at_sold"]), "roi_at_sold",
                    lambda r: "; ".join(SPN.get(r["cid"], [])[:3]) or "—", lambda r: (r["variant_notes"] + (" " if r["variant_notes"] else "") + VER.get(r["cid"], {}).get("finding", "")).strip()[:260] or "—"],
               ["#", "Vehicle", "Part", "Donors", "Yard $", "Sold/90d", "Sold median", "Ask median", "Supply (mo)", "Net @ sold", "ROI", "Part #s in sold titles", "Variant / checks"])
    s += f"""
**Excluded although sold-verified:** {", ".join(EVS.get("excluded_buys", [])) or "none"}. The Civic ABS module is high return risk, and some units need VIN setup.

**How to use it at the yard:**
- Pull only listed parts from listed donors.
- Match the variant where the table names one: HID vs halogen headlights, digital vs manual climate controls, nav vs non-nav displays.
- Photograph the part-number label.
- The *Recheck sold comps* link in the field guide opens the same sold search on eBay.

## Failed on sold data (do not buy)
"""
    fail = sorted([r for r in ev if r["evidence_verdict"] == "PASS (sold data)"], key=lambda r: -(num(r["used_median_ask"]) or 0))
    s += table(fail, [lambda r: f'{r["make"]} {r["model"]} {r["years"]}', lambda r: r["component_name"].split(" (")[0], lambda r: f2(r["used_median_ask"]), lambda r: f2(r["sold_median"]),
                      lambda r: f'{float(r["sold_units_90d"]):.0f}', lambda r: f2(r["net_at_sold"]), "verdict_reason"],
               ["Vehicle", "Part", "Ask median", "Sold median", "Sold/90d", "Net @ sold", "Why it fails"])
    # market gaps
    gaps = sorted([r for r in ev if r["evidence_verdict"] == "BUY" and (num(r["months_of_supply"]) or 9) <= 1.0 and (num(r["sold_units_90d"]) or 0) >= 30],
                  key=lambda r: num(r["months_of_supply"]))
    s += """
## Market gaps shown by sales, not asks
A genuine gap is a part that sells steadily while little used stock is listed: ≤ 1 month of supply, ≥ 30 sold listings per 90 days, and profitable at the sold price. These are the parts where an extra seller is absorbed fastest.

"""
    s += table(gaps, [lambda r: f'{r["make"]} {r["model"]} {r["years"]}', lambda r: r["component_name"].split(" (")[0], lambda r: f'{float(r["sold_units_90d"]):.0f}', "active_listings", "months_of_supply", lambda r: f2(r["sold_median"]), lambda r: f2(r["net_at_sold"]), "yard_units"],
               ["Vehicle", "Part", "Sold/90d", "Active used", "Supply (mo)", "Sold median", "Net @ sold", "Donors"])
    # component rollup from sold data
    roll = collections.defaultdict(lambda: [0, 0.0, 0, 0])
    for r in ev:
        d = roll[r["component_name"].split(" (")[0]]; d[0] += 1; d[1] += num(r["sold_units_90d"]) or 0; d[2] += r["evidence_verdict"] == "BUY"; d[3] += int(r["yard_units"] or 0)
    TS = D("data/transaction_signals.csv")
    s += """
## High-volume components in actual transactions
**Sold listings per 90 days, summed over the candidates checked.** Shared-platform listings can count under two generations.

"""
    s += "| Component | Candidates checked | Sold listings/90d | Sold-verified BUYs | Donors in yard |\n|---|---|---|---|---|\n"
    for k, d in sorted(roll.items(), key=lambda kv: -kv[1][1]): s += f"| {k} | {d[0]} | {d[1]:,.0f} | {d[2]} | {d[3]} |\n"
    s += """
**Lifetime units sold on multi-quantity listings (Browse `estimatedSoldQuantity`, first-pass probe).** New aftermarket units show where buyers replace a part at scale; used units show OEM pulls that sell repeatedly.

"""
    s += table(TS[:12], ["component_name", "new_units_sold_lifetime", "new_units_per_listing", "used_units_sold_lifetime", "candidates", "ask_side_conditional_buys", "shortlisted"],
               ["Component", "New units (lifetime)", "New units / listing", "Used units (lifetime)", "Candidates", "Ask-side CBs", "Shortlisted"])
    s += """
**What the transaction data shows that the asking-price ranking missed:**
- **Electronics and lighting carry the volume and the margin.**
  - Prius multi-function displays: ~700 sold listings per 90 days against 14 active listings.
  - 2001–07 Highlander climate controls: ~560 per 90 days. Digital units sell for ~$244, manual ~$127.
  - Super Duty clusters, WK2 headlights and Lambda Bose amps each have hundreds of sales per 90 days.
  - Asking-price scoring ranked several of these below interior trim.
- **Console lids sell in volume but cheaply.** Most clear only $30–40 net. The aftermarket sells console lids and visors by the thousand (172 units per listing for lids), which caps used OEM prices.
- **Window switches are the clearest false positive.** Hundreds sell, but at $40–55 delivered, and the $15 yard price leaves under $15 net.
- **Market depth isn't the same as velocity.** The Econoline cup holder and spoiler brake lights sell only 15–90 per 90 days, but with little supply and high prices, so each pull is worth more than a fast-moving $50 part.

## OEM part numbers and compatibility (strongest opportunities)
Part numbers below come from **sold** titles (`data/sold_part_numbers.csv`, ≥2 independent sold listings). Where marked, they were checked against dealer or GM catalog pages (`data/oem_verification.csv`). Seller titles are not authoritative: match the label on the donor part.

"""
    for r in D("data/oem_verification.csv"):
        s += f"- **{r['cid']}** ({r['status']}): {r['finding']} Sources: {r['sources']}\n"
    s += """
## Next evidence to buy
- **CompsAPI, after the monthly reset:** nine second-wave queries are queued in `scripts/compsapi_run.py`. These are the CX-9, Charger and Flex headlights, Journey and Highlander amps, Compass radio, Sentra climate control, 328i headlight and Century console lid. After those, `data/compsapi_next_plan.csv` ranks 90 more.
- **Manual Terapeak (no quota):** run the first rows of `reports/terapeak_search_list.csv`. Each row has the exact keywords, filters and the BUY threshold. Enter results in `data/manual_sold_observations.csv`; `evidence.py` treats them like CompsAPI data.

| # | Terapeak keywords | Count only titles for years | BUY if |
|---|---|---|---|
"""
    for r in D("reports/terapeak_search_list.csv")[:20]: s += f"| {r['priority']} | {r['terapeak_keywords']} | {r['years_to_match']} | {r['buy_if']} |\n"
    s += f"""
## Limitations
- **Coverage:** sold data covers {EVS['with_sold_data']} candidates (the highest-value ones with donors on the lot). Everything else is still asking-price evidence.
- **Window length:** CompsAPI returns the newest 240 sales per call. For busy searches the window is 5–30 days, and the 90-day rate is extrapolated from it. Seasonality isn't measured.
- **Missing fields:** no seller identity in the sold data, so seller concentration is unknown. Best Offer acceptance wasn't requested (`best_offer=verify` would add it, at the same cost).
- **Active-listing counts:** used for supply, these come from the eBay compatibility filter and are capped at 200 per query.
- **Price variants:** variants (HID vs halogen, digital vs manual, nav vs non-nav, colors) can move prices 2×. The medians mix them unless a variant split is shown.
"""
    open("reports/K_sales_evidence_and_shortlist.md", "w").write(s)
    print("report K written")
