"""Generate Markdown reports A-I from the datasets. 0 API calls."""
import csv, collections, json, os, sys, statistics, datetime
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C

D = lambda p: list(csv.DictReader(open(p)))
sc = D("data/opportunity_scores.csv"); gens = D("data/vehicles_generations.csv"); comp = D("data/competitors.csv")
veh = D("data/yard_shopping_list_by_vehicle.csv"); inv = D("data/junkyard_inventory.csv"); log = D("data/api_request_log.csv")
sv = D("data/search_volume.csv"); pns = {r["cid"]: r["top_part_numbers_by_title_frequency"] for r in D("data/oem_part_numbers.csv")}
A = json.load(open("data/assumptions.json"))
os.makedirs("reports", exist_ok=True)
f2 = lambda x: "—" if x in ("", "None", None) else (f"${float(x):,.0f}" if float(x) >= 100 else f"${float(x):,.2f}")
pct = lambda x: "—" if x in ("", "None", None) else f"{float(x)*100:.0f}%"
def table(rows, cols, heads):
    s = "| " + " | ".join(heads) + " |\n|" + "---|" * len(heads) + "\n"
    for r in rows: s += "| " + " | ".join(str(c(r)) if callable(c) else str(r.get(c, "")) for c in cols) + " |\n"
    return s
BANNER = ("> **Evidence status (read first):** every eBay price here is from **active listings (asking prices)** via the eBay Browse API on 2026-12-07. "
          "**Sold history (30/60/90-day units, sold prices) was not retrievable**: your eBay keyset has no Marketplace Insights access, and CompsAPI (sold data) "
          "is blocked by a Fortinet firewall on the network this research ran on. Transaction evidence is limited to lifetime `estimatedSoldQuantity` on "
          "multi-quantity listings. No item is rated BUY until sold data confirms it — see Report I for the exact searches that will.\n")
nz = lambda r: float(r["net_real"]) if r["net_real"] not in ("", "None") else -999
viable = [r for r in sc if r["classification"] != "SKIP"]
top100 = sorted([r for r in sc if r["classification"] == "CONDITIONAL BUY"], key=lambda r: -float(r["score"])) + \
         sorted([r for r in sc if r["classification"] == "RESEARCH REQUIRED"], key=lambda r: -float(r["score"]))
top100 = top100[:100]

# ---------------- Report A ----------------
s = "# Report A — Popular Vehicle Market Intelligence\n\n" + BANNER + "\n"
s += ("Ranking blends (a) realistic net profit available per donor from CONDITIONAL BUY parts, (b) the best single component score, and (c) how many of that "
      "generation sit in Chesterfield's three yards today. Popularity reasoning is qualitative (US sales history / longevity), not a measured registration count.\n\n")
s += table(gens[:60], ["gen_id", lambda r: f'{r["make"]} {r["model"]}', "years", "why", "components_tested", "conditional_buys", "best_components",
                       lambda r: f2(r["net_per_donor_real"]), "chesterfield_count_2026_12_07", "opportunity_rating"],
           ["Gen", "Vehicle", "Years", "Why it matters", "Parts tested", "Cond. buys", "Best parts (realistic net each)", "Net/donor", "In yard now", "Rating"])
s += """
## Patterns across vehicles
1. **Trucks, body-on-frame SUVs and enthusiast cars carry the profit.** Tacoma, Wrangler TJ, F-150 2015-20, Super Duty, Ram, 4Runner, GX470, MX-5 and Pilot dominate. Commuter sedans (Altima, Sentra, Civic, Corolla, Malibu, Focus) are heavily stocked by large recyclers at $25–40 with free shipping, so their switches and panels mostly land in SKIP.
2. **Flat yard pricing is your edge.** Chesterfield charges the same $7 for any sun visor and $8 for any console lid, so the most profitable pulls are color- and trim-specific interior parts from vehicles whose owners pay up: console lids, visors and overhead consoles.
3. **The yard mix doesn't match the profit mix.** Today's yards are mostly Accord (81), Altima (65), Sentra (58), Focus (56), Civic (55) and Camry (52), and these are the weakest generations for small parts. High-value donors (Tacoma, 4Runner, Wrangler, GX, newer F-150/Ram) are rare: 0–3 each. Act fast when the Wishlist text alert fires.
4. **Not covered (RESEARCH next):** Sentra, Focus 2012-18, Cruze, Fusion 2013+, Malibu 2013+, Avalon, Lexus ES/GS, Lincoln Town Car and Grand Marquis are common in the yard but weren't in the candidate set.
"""
open("reports/A_vehicle_market_intelligence.md", "w").write(s)

# ---------------- Report B ----------------
s = "# Report B — Top 100 Small OEM Components (ranked)\n\n" + BANNER
s += f"""
Rows 1–{sum(r['classification']=='CONDITIONAL BUY' for r in top100)} are CONDITIONAL BUY; the rest are RESEARCH REQUIRED (economics look viable but evidence is thin, or there's risk). **No row is BUY**, because no sold data was available.
Column notes: *Active* = used listings with EXACT fitment for that generation (sample capped at 200 per query). *Median ask* = median asking price of those listings.
*Exp. sale* = {A['sold_note']} *Aftermarket* = best-selling new substitute (lifetime units sold at its price). Net = after fees ({A['fvf_rate']*100:.1f}% FVF on item+ship+tax and ${A['per_order_fee']}/order), free-shipping label, packaging, return reserve, ${A['overhead_per_part']} visit overhead and 6% yard tax.
30/60/90-day sold units are **not available** (Report I).

"""
s += table([dict(r, n=i) for i, r in enumerate(top100, 1)],
           ["n", lambda r: f'{r["make"]} {r["model"]} {r["years"]}', "component_name", lambda r: pns.get(r["cid"], "")[:60], "used_n", "used_sellers",
            lambda r: f2(r["used_median"]), lambda r: f2(r["exp_sale_real"]),
            lambda r: (f'{r["am_best_sold"]} sold @ {f2(r["am_best_price"])}' if r["am_best_sold"] not in ("0", "") else "none seen"), "aftermarket_pressure",
            lambda r: f2(r["yard_price"]), lambda r: f2(r["ship_est"]), lambda r: f'{f2(r["net_cons"])} / {f2(r["net_real"])} / {f2(r["net_opt"])}',
            lambda r: pct(r["roi_real"]), lambda r: f2(r["max_acq_price"]), "removal_min", "return_risk", "score", lambda r: r["confidence"].split(" (")[0], "classification"],
           ["#", "Vehicle", "Component", "OEM part # (title-mined, unverified)", "Active", "Sellers", "Median ask", "Exp. sale", "Aftermarket", "AM pressure",
            "Yard $", "Ship", "Net cons/real/opt", "ROI", "Max pay", "Min", "Return risk", "Score", "Confidence", "Class"])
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
| CompsAPI (sold listings) | ⛔ **blocked by network**: TLS to compsapi.com is intercepted by a Fortinet firewall (cert issuer "Fortinet … FG6H1ETB21903761"). Not bypassed. | 100/month | 0 calls used, full allowance remains |
| seodata.dev keyword volume | ✅ | 50/day, 500/month | 46 lookups (`data/search_volume.csv`) |
| RedditAPIs | ✅ key present | $0.50 credit | **0 calls used** (reserved; low value vs. cost) |
"""
s += f"\n## Calls consumed\n- eBay Browse live calls: **{live_browse}** (~{live_browse/50:.0f}% of one day's 5,000). Plus {sum(v for (a,e,fc),v in c.items() if a=='ebay' and fc=='True')} cache hits at zero cost.\n"
s += "- seodata: 46 keyword lookups (30 remaining today; ~480 this month).\n- CompsAPI: 0 / 100. RedditAPIs: 0.\n- Every call is logged in `data/api_request_log.csv` (no secrets). Raw responses are cached in `data/cache/` and reused automatically.\n"
s += """
## Coverage
- 99 vehicle generations × 30 component types = **357 generation-component candidates** plus 14 cross-make searches. 371 evaluated, 76k+ active listings analyzed, 678 listings probed for lifetime sold quantity.
- 2,300 Chesterfield vehicles scraped (all 3 yards).

## Inaccessible / missing data
- **30/60/90-day sold units, sold prices, true sell-through:** missing for every item.
- Accepted best-offer prices: not available (and shouldn't be treated as sold prices anyway).
- Exact OEM catalog fitment: part numbers are mined from seller titles and are **unverified**.
- Return reasons, seasonal patterns: not measured.

## Assumptions (see `data/assumptions.json`)
""" + "\n".join(f"- **{k}**: {v}" for k, v in A.items()) + """

## How to get the missing sold data (prioritized)
1. **eBay Seller Hub → Research → Product Research (Terapeak)**, free for sellers. For each row in `reports/terapeak_search_list.csv`: Sold tab, Last 90 days (also 1 year), Condition = Used, Category = eBay Motors > Parts & Accessories. Record *Total sold*, *Avg sold price*, *Sell-through* and *Total sellers* in `data/manual_sold_observations.csv` (template created).
2. **CompsAPI** from a network that doesn't intercept TLS (for example, home internet): `python3 scripts/compsapi_run.py --dry-run` first to see the 60 planned queries, then confirm the endpoint path in their docs (the client has a placeholder path), then `python3 scripts/compsapi_run.py --budget 60`. That keeps 40 of the 100 monthly calls in reserve.
3. **Re-score:** `python3 scripts/analyze.py && python3 scripts/match_yard.py && python3 scripts/build_reports.py`. Items with ≥5 sales/month, a realistic net of $20 or more, and a sold-to-active ratio of 1.0 or higher are promoted to BUY.

## Recommended future API refreshes
- Weekly: Chesterfield scrape (free) plus re-match.
- Monthly: re-run `validate.py` with `refresh=True` for the top 60 cids only (~120 Browse calls).
- Next research batch: add Sentra, Focus 2012-18, Cruze, Fusion 2013-20, Malibu 2013+, Avalon, Lexus ES/GS, Town Car / Grand Marquis, and components such as OEM floor liners, factory amplifiers, backup cameras and center caps per wheel design.

## Security note
API keys were pasted into chat and are stored only in `.env` (chmod 600, git-ignored). They aren't in logs, caches or reports. Rotate the CompsAPI `sk_live` key and the eBay cert ID if this chat is shared.
"""
open("reports/I_api_usage_and_limitations.md", "w").write(s)

# Terapeak list
with open("reports/terapeak_search_list.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["priority", "cid", "terapeak_keywords", "filters", "what_to_record"])
    for i, r in enumerate(top100[:60], 1):
        w.writerow([i, r["cid"], f'{r["years"]} {r["model"].split("/")[0]} {r["component_name"].split(" (")[0].lower()}',
                    "Sold · Last 90 days (repeat 1 year) · Condition: Used · eBay Motors > Parts & Accessories · exclude 'for parts'",
                    "total sold, avg sold price, sell-through %, # sellers, top seller"])
with open("data/manual_sold_observations.csv", "w", newline="") as f:
    csv.writer(f).writerow(["date", "cid", "source", "window_days", "units_sold", "avg_sold_price", "median_sold_price", "sell_through_pct", "active_listings", "sellers", "notes"])
print("reports written")
