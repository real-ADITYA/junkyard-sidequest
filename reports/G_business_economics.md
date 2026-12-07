# Report G — Business Economics & Launch Strategy

> **Evidence status (read first):** every eBay price here is from **active listings (asking prices)** via the eBay Browse API on 2026-12-07. **Sold history (30/60/90-day units, sold prices) was not retrievable**: your eBay keyset has no Marketplace Insights access, and CompsAPI (sold data) is blocked by a Fortinet firewall on the network this research ran on. Transaction evidence is limited to lifetime `estimatedSoldQuantity` on multi-quantity listings. No item is rated BUY until sold data confirms it — see Report I for the exact searches that will.

## Unit economics (median CONDITIONAL BUY part)
Median realistic net per sold unit across the 50 conditional buys is **$33.61**. Yard cost per part is usually $7–$15 (+6% tax), so **capital is not the constraint. Time and sell-through are.**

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
| Realistic | 32 (4 visits × 8) | 60% | $34 | **$645** | ~29 |
| Optimistic | 40 | 75% | $45 | **$1,350** | ~35 |

Hours = (removal ~8 min + processing 20 min + walking 5 min) per part, plus ~2.5 h per visit for travel and check-in. Unsold parts aren't profit: they're inventory at cost.

## Break-even and targets
- Tool and supply payback at the realistic net: **~14 sales**.
- To net $500 / $1,000 / $2,000 a month you need ~**15 / 30 / 60** sales a month at $33.61 net each. At 60% sell-through that means pulling ~25 / 50 / 100 parts a month.
- Estimated weekly time: **5–9 hours** at the realistic scenario.

## First 15–20 components to target (start here)
| Vehicle | Component | Exp. sale | Net (real) | Min | AM pressure |
|---|---|---|---|---|---|
| Honda Pilot 2009-2015 | Center console lid / armrest | $93.50 | $52.59 | 5 | HIGH |
| Mazda MX-5 Miata 2006-2015 | Sun visor | $93.42 | $55.08 | 4 | MODERATE |
| Toyota 4Runner 2003-2009 | Center console lid / armrest | $69.99 | $33.17 | 5 | HIGH |
| Ford F-150 2015-2020 | Center console lid / armrest | $128 | $80.66 | 5 | LOW/UNKNOWN |
| Toyota Camry 2012-2014 | Center console lid / armrest | $84.99 | $45.56 | 5 | LOW/UNKNOWN |
| Honda Element 2003-2011 | Sun visor | $73.18 | $38.37 | 4 | LOW/UNKNOWN |
| Toyota Sienna 2011-2020 | Sliding door handle (minivan) | $85.00 | $49.69 | 12 | LOW/UNKNOWN |
| Ford Explorer 2011-2019 | Center console lid / armrest | $80.31 | $41.69 | 5 | LOW/UNKNOWN |
| Ford F-250/F-350 Super Duty 2008-2016 | Center console lid / armrest | $127 | $80.66 | 5 | MODERATE |
| Honda CR-V 2012-2016 | Sun visor | $72.24 | $37.59 | 4 | LOW/UNKNOWN |
| Jeep Grand Cherokee 2011-2021 | Center console lid / armrest | $76.49 | $38.54 | 5 | LOW/UNKNOWN |
| Toyota Tacoma 2005-2015 | Overhead console | $84.12 | $42.54 | 6 | LOW/UNKNOWN |
| Ram 1500 2009-2018 | Center console lid / armrest | $115 | $70.14 | 5 | LOW/UNKNOWN |
| Dodge Challenger 2008-2014 | Sun visor | $76.63 | $41.21 | 4 | LOW/UNKNOWN |
| Toyota Tundra 2007-2013 | Center console lid / armrest | $72.85 | $35.54 | 5 | LOW/UNKNOWN |
| Dodge Ram 1500 2002-2008 | Center console lid / armrest | $72.22 | $35.02 | 5 | LOW/UNKNOWN |
| Jeep Wrangler 1997-2006 | Center console lid / armrest | $144 | $94.70 | 5 | LOW/UNKNOWN |
| Lexus GX470 2003-2009 | Sun visor | $67.75 | $33.88 | 4 | LOW/UNKNOWN |
| Lexus GX470 2003-2009 | Master power window switch (driver) | $76.49 | $33.34 | 6 | LOW/UNKNOWN |
| Toyota Tacoma 2005-2015 | Glove box assembly/door | $124 | $46.84 | 8 | LOW/UNKNOWN |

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
