# Report J — Research Coverage Audit

Audit date 2026-12-07. Built by `scripts/coverage_audit.py` and `scripts/discover.py --plan` from cached data only (0 API calls).
Full machine-readable versions: `data/coverage_matrix.csv` (one row per generation), `data/coverage_by_vehicle.csv` (one row per yard vehicle), `data/research_queue.csv` (every planned request).

## 1. How the first pass chose vehicles and components
- **Vehicles:** 99 generations were written by hand into `scripts/candidates.py` from general knowledge of US popularity and enthusiast demand ("#1 US car", "cult truck"...). They were **not derived from Chesterfield's inventory**: 13 of the 99 have no vehicle in the yard today, while models such as Sentra (57), Focus (56) and Cruze (31) were left out.
- **Components:** chosen from a **predetermined list of 28 component types** (master window switch, climate panel, console lid, visor, door handles, overhead console, etc.), assigned by hand, 2–11 per generation. Plus 14 cross-make searches (key fobs, auto-dim mirrors, center caps by brand). **None were discovered from market data**; eBay was only used to *validate* the list.
- **Consequence:** the list was weighted toward interior trim, which is where trucks/SUVs are strongest. Four types were tested only on trucks (4WD selector switch, Headlight switch, OEM jack / tool kit, Third brake light (CHMSL)). Electronics and modules with well-known car failure patterns were never tested.
- **Generation-boundary errors found:** the Impreza entry ran 2008-2014 with 2011 fitment, but 2012-2014 Imprezas are a different generation (GJ/GP), so those 3 yard cars were matched to the wrong parts. VW "Mk5" (2005-2014) also merges Mk5 and Mk6. The new taxonomy splits both.

## 2. Answers to the audit questions
| Question | Answer |
|---|---|
| Vehicles scraped | **2274** (Richmond, Southside, Fort Lee), 31 makes |
| Unique make/model strings | **355** (354 after merging "Grand Caravan." / "Grand Caravan") |
| Generations present in the yard | **369**: 255 defined generations + 114 long-tail buckets (138 vehicles: classics, one-offs, odd years) |
| Generations researched in the first pass | **99** (371 candidates). Only **86** of them have a vehicle in the yard. Mapped onto today's yard generations: 70 fully covered, 17 partly (some model years outside the researched range), 282 not at all |
| Yard vehicles inside a researched generation and year range | **818 / 2274 (36.0%)** |
| Candidates now planned | **1079** generation × component pairs across 273 generations and 52 component types; **357** have market data |
| Vehicles by status now | QUEUED 1287, PARTIAL 725, RESEARCHED 124, LONG TAIL 138 |

## 3. Coverage by manufacturer (first pass)
| Make | In yard | In a researched generation | Coverage |
|---|---|---|---|
| FORD | 383 | 117 | 31% |
| CHEVROLET | 312 | 115 | 37% |
| NISSAN | 212 | 70 | 33% |
| HONDA | 190 | 126 | 66% |
| TOYOTA | 158 | 49 | 31% |
| DODGE | 130 | 38 | 29% |
| HYUNDAI | 108 | 36 | 33% |
| GMC | 69 | 43 | 62% |
| CHRYSLER | 67 | 29 | 43% |
| JEEP | 65 | 44 | 68% |
| VOLKSWAGEN | 62 | 33 | 53% |
| BMW | 52 | 30 | 58% |
| BUICK | 47 | 9 | 19% |
| MAZDA | 45 | 7 | 16% |
| SUBARU | 40 | 17 | 42% |
| MERCURY | 38 | 7 | 18% |
| KIA | 37 | 8 | 22% |
| LINCOLN | 29 | 0 | 0% |
| CADILLAC | 28 | 3 | 11% |
| ACURA | 27 | 8 | 30% |
| VOLVO | 26 | 7 | 27% |
| LEXUS | 25 | 7 | 28% |
| MERCEDES-BENZ | 22 | 6 | 27% |
| SATURN | 22 | 0 | 0% |
| PONTIAC | 21 | 0 | 0% |
| INFINITI | 18 | 5 | 28% |
| AUDI | 16 | 4 | 25% |
| MITSUBISHI | 11 | 0 | 0% |
| MINI | 9 | 0 | 0% |
| LAND ROVER | 4 | 0 | 0% |
| TESLA | 1 | 0 | 0% |

Manufacturers with **zero** first-pass coverage: Lincoln, Saturn, Pontiac, Mitsubishi, Mini, Land Rover, Tesla. Under 25%: Buick (19%), Mazda (16%), Mercury (18%), Kia (22%), Cadillac (11%).

## 4. Is "trucks and SUVs are the best opportunity" supported?
Like-for-like test on the first-pass data, restricted to component types tested on **both** truck/SUV and car/CUV/van generations (removes the component-mix effect):

| Component | Truck/SUV gens | Truck/SUV net (gen-weighted avg of segment medians) | Truck/SUV buy rate | Car/CUV/van gens | Car/CUV/van net (same) | Car/CUV/van buy rate |
|---|---|---|---|---|---|---|
| Cargo cover (retractable) | 3 | $-43.20 | 0% | 13 | $-10.26 | 0% |
| Wheel center cap (OEM) | 6 | $0.09 | 0% | 1 | $-2.26 | 0% |
| Center console lid / armrest | 22 | $24.97 | 59% | 17 | $16.87 | 24% |
| Cup holder | 2 | $26.73 | 100% | 5 | $15.24 | 0% |
| Glove box assembly/door | 6 | $-0.05 | 17% | 1 | $-17.15 | 0% |
| Climate/heater control panel | 27 | $6.10 | 4% | 38 | $-4.28 | 3% |
| Interior door handle | 18 | $1.48 | 0% | 13 | $0.89 | 0% |
| Master power window switch (driver) | 37 | $3.21 | 8% | 58 | $-2.32 | 4% |
| Overhead console | 15 | $18.65 | 33% | 3 | $8.99 | 0% |
| Sun visor | 12 | $16.76 | 42% | 23 | $15.93 | 26% |

Equal-weighted across these 10 components: truck/SUV buy rate **26%** vs car/CUV/van **6%**.

**Verdict:** for interior trim and switches, trucks/SUVs do outperform like-for-like, so the earlier finding is not purely selection bias. But the claim that trucks/SUVs are *the* best opportunity overall is **not supported yet**: 1287 yard vehicles sit in generations with no market data, and the module/electronics categories with documented car failure patterns (DPS6 TCM, Nissan ESCL, Prius MFD, GM/Volvo/VW clusters, BMW/MINI FRM, Uconnect screens) are untested. Treat it as a hypothesis until the queue in section 6 runs.

## 5. How the expanded research selects vehicles and components
1. **Every yard vehicle gets a generation** (`scripts/generations_all.py`, most-specific match; anything unmatched becomes an explicit long-tail bucket). Nothing is dropped silently.
2. **Priority score (0–100)**, no profitability prior: 35% yard availability (log of units), 20% estimated US installed-base tier (A >2M units sold … D <0.3M, order-of-magnitude estimate), 15% documented failure pattern, 15% neutral value prior (same for all, so no segment is favoured), 15% shared-platform parts.
3. **Components come from three sources, labelled in `origin`:** (a) the first-pass list, (b) **vehicle-specific failure-pattern hypotheses** per generation (e.g. Focus 2012-18 DPS6 TCM, Maxima/Murano/Rogue steering lock, Prius MFD, GMT800 cluster, Panther auto-climate, Uconnect 8.4), (c) **market-discovered components**: stage A pulls every used listing category and up to 800 used-listing titles per generation *with no keyword*, classifies them into 58 part types, and auto-queues any type with ≥3 listings and a median ask ≥ $40. Types without a spec are reported as "discovered, needs spec".
4. **Shared parts** are queried once per platform group (12 groups, e.g. DPS6 TCM Focus+Fiesta, Nissan ESCL across 5 generations, GM 2003-06 truck/SUV clusters).

## 6. Request plan (cache first)
| Stage | Requests | Already cached | New eBay calls |
|---|---|---|---|
| A1 discovery | 255 | 0 | 255 |
| A2 sub-category discovery | 765 | 0 | 765 |
| B shared-platform | 24 | 0 | 24 |
| C validation | 3322 | 918 | 2404 |

**Total new eBay calls: 3448** plus ~1 getItems call per 20 listings; ~150-300 calls for the top 300-600 candidates. eBay Browse default quota is 5,000/day, so the whole plan fits in one day. Existing cache answers every first-pass request (0 calls).

**Blocker:** `.env` (eBay keys) is not present in this checkout, so no new requests were made. Once it is restored:
```
python3 scripts/discover.py --run --max-calls 1100   # stages A + B, then mines discovered components
python3 scripts/validate.py                          # stage C, priority order, cache first
python3 scripts/sold_probe.py 300 3                  # stage D
python3 scripts/analyze.py && python3 scripts/coverage_audit.py && python3 scripts/match_yard.py && python3 scripts/build_datasets.py && python3 scripts/build_reports.py && python3 scripts/build_field_guide.py
```

## 7. Coverage matrix: every generation in the yard
Sorted by research priority. *Tested/planned* counts components with market data against components queued for that generation.

| Pri | Gen | Vehicle | Yard years | Segment | US base | Yard qty | Rich/South/FtLee | First pass | Tested/planned | Best net (1st pass) | Queued components | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FOR-FOCUS-3 | Ford Focus | 2012-2018 | car-compact | A | 30 | 16/10/4 | NOT RESEARCHED | 0/5 |  | tcm; apim; nav_radio; master_switch; hvac_control | 86.7 |
| 2 | NIS-ALTIMA-4 | Nissan Altima | 2007-2012 | car-mid | A | 28 | 7/13/8 | RESEARCHED | 4/5 | $14.57 | escl | 86.2 |
| 3 | GM-GMT800-SUV | Chevrolet/GMC/Cadillac Tahoe/Suburban/Yukon/Escalade | 2000-2006 | suv | A | 22 | 8/6/8 | RESEARCHED | 4/8 | $26.37 | cluster; tccm; hvac_control; fourwd_switch | 84.2 |
| 4 | FOR-PANTHER | Ford/Mercury Crown Victoria/Grand Marquis | 1992-2011 | car-full | A | 15 | 6/6/3 | NOT RESEARCHED | 0/6 |  | hvac_control; master_switch; cluster; keypad; seat_switch; console_lid | 81.1 |
| 5 | FOR-TAURUS-4 | Ford Taurus/Sable | 1996-2004 | car-full | A | 15 | 11/1/3 | NOT RESEARCHED | 0/4 |  | int_door_handle; hvac_control; cluster; master_switch | 81.1 |
| 6 | GM-GMT800 | Chevrolet/GMC Silverado/Sierra 1500 | 1999-2006 | truck-full | A | 12 | 7/1/4 | RESEARCHED | 11/14 | $23.28 | cluster; tccm; abs_mod | 79.3 |
| 7 | GM-GMT325 | Chevrolet/GMC S-10/Sonoma/Blazer/Jimmy | 1994-2004 | truck-small | A | 32 | 15/8/9 | NOT RESEARCHED | 0/7 |  | hvac_control; int_door_handle; cluster; fourwd_switch; glove_box; master_switch; console_lid | 78.3 |
| 8 | GM-MALIBU-7 | Chevrolet Malibu | 2008-2012 | car-mid | A | 20 | 11/4/5 | PARTIAL (some years outside researched range) | 2/4 | $-4.47 | eps_motor; cluster | 77.4 |
| 9 | GM-IMPALA-9 | Chevrolet Impala/Monte Carlo | 2006-2016 | car-full | A | 24 | 11/6/7 | PARTIAL (some years outside researched range) | 3/5 | $9.50 | cluster; int_door_handle | 75.9 |
| 10 | DOD-RT | Dodge/Chrysler Grand Caravan/Town & Country/Routan | 2008-2020 | minivan | A | 24 | 14/7/3 | PARTIAL (some years outside researched range) | 5/7 | $63.69 | slide_motor; nav_radio | 75.9 |
| 11 | BMW-E90 | BMW 3 Series E90 | 2006-2010 | car-lux | B | 16 | 4/6/6 | RESEARCHED | 3/6 | $3.72 | frm; hvac_control; nav_radio | 75.6 |
| 12 | GM-GMT360 | Chevrolet/GMC Trailblazer/Envoy | 2002-2008 | suv | B | 16 | 6/5/5 | RESEARCHED | 4/6 | $8.99 | cluster; fourwd_switch | 75.6 |
| 13 | FOR-FIESTA-6 | Ford Fiesta | 2011-2018 | car-compact | B | 16 | 7/8/1 | NOT RESEARCHED | 0/4 |  | tcm; apim; master_switch; hvac_control | 75.6 |
| 14 | JEEP-WK2 | Jeep Grand Cherokee | 2011-2019 | suv | A | 7 | 5/2/0 | RESEARCHED | 3/4 | $38.54 | nav_radio | 75.2 |
| 15 | GM-CRUZE-1 | Chevrolet Cruze/Verano | 2011-2016 | car-compact | A | 31 | 12/14/5 | NOT RESEARCHED | 0/5 |  | hvac_control; nav_radio; master_switch; cluster; bcm | 75.0 |
| 16 | FOR-FOCUS-1 | Ford Focus | 2001-2007 | car-compact | A | 13 | 7/3/3 | NOT RESEARCHED | 0/5 |  | ign_cyl; hvac_control; int_door_handle; cluster; master_switch | 74.0 |
| 17 | FOR-EXPLORER-3 | Ford Explorer/Mountaineer | 2002-2005 | suv | A | 18 | 10/2/6 | RESEARCHED | 4/6 | $15.16 | fourwd_switch; keypad | 73.6 |
| 18 | GM-DELTA-1 | Chevrolet/Saturn/Pontiac Cobalt/HHR/Ion/G5 | 2004-2011 | car-compact | A | 24 | 12/7/5 | NOT RESEARCHED | 0/5 |  | ign_cyl; eps_motor; hvac_control; int_door_handle; cluster | 72.9 |
| 19 | CHR-LD | Chrysler/Dodge 300/Charger | 2011-2014 | car-full | A | 5 | 4/1/0 | NOT RESEARCHED | 0/4 |  | nav_radio; master_switch; console_lid; hvac_control | 72.8 |
| 20 | GM-EQUINOX-2 | Chevrolet/GMC Equinox/Terrain | 2010-2017 | cuv | A | 33 | 16/9/8 | RESEARCHED | 3/4 | $15.02 | nav_radio | 72.5 |
| 21 | FOR-FUSION-2 | Ford Fusion/MKZ | 2013-2019 | car-mid | A | 21 | 10/8/3 | NOT RESEARCHED | 0/5 |  | apim; nav_radio; hvac_control; master_switch; backup_cam | 71.8 |
| 22 | NIS-ALTIMA-5 | Nissan Altima | 2013-2017 | car-mid | A | 27 | 13/9/5 | RESEARCHED | 2/4 | $5.12 | nav_radio; hvac_control | 70.9 |
| 23 | FOR-EXPLORER-2 | Ford Explorer/Mountaineer | 1996-2001 | suv | A | 12 | 3/5/4 | NOT RESEARCHED | 0/6 |  | overhead_console; keypad; fourwd_switch; hvac_control; int_door_handle; master_switch | 70.3 |
| 24 | TOY-PRIUS-XW20 | Toyota Prius | 2004-2009 | car-compact | B | 8 | 5/2/1 | RESEARCHED | 3/5 | $-11.21 | mfd; cluster | 70.2 |
| 25 | TOY-COROLLA-E130 | Toyota Corolla/Matrix/Vibe | 2003-2008 | car-compact | A | 11 | 4/2/5 | NOT RESEARCHED | 0/4 |  | master_switch; hvac_control; cluster; int_door_handle | 69.7 |
| 26 | FOR-F150-10 | Ford F-150/F-150 Heritage | 1997-2004 | truck-full | A | 16 | 5/5/6 | NOT RESEARCHED | 0/8 |  | int_door_handle; cluster; fourwd_switch; overhead_console; hvac_control; master_switch; console_lid; third_brake | 69.6 |
| 27 | GM-IMPALA-8 | Chevrolet Impala/Monte Carlo | 2000-2005 | car-full | A | 10 | 7/0/3 | NOT RESEARCHED | 0/5 |  | cluster; hvac_control; master_switch; int_door_handle; ign_cyl | 68.9 |
| 28 | NIS-ROGUE-1 | Nissan Rogue/Rogue Select | 2008-2014 | cuv | A | 9 | 0/3/6 | PARTIAL (some years outside researched range) | 2/4 | $-2.67 | escl; hvac_control | 68.1 |
| 29 | FOR-ESCAPE-1 | Ford Escape/Mariner/Tribute | 2001-2007 | cuv | A | 19 | 7/6/6 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; int_door_handle; cluster | 68.0 |
| 30 | RAM-DR | Dodge Ram 1500 | 2002-2008 | truck-full | A | 12 | 5/3/4 | RESEARCHED | 6/8 | $35.02 | cluster; fourwd_switch | 67.3 |
| 31 | TOY-CAMRY-XV30 | Toyota Camry/Solara | 2002-2006 | car-mid | A | 17 | 3/5/9 | NOT RESEARCHED | 0/6 |  | master_switch; hvac_control; console_lid; sun_visor; amp; int_door_handle | 67.1 |
| 32 | GM-LAMBDA | Chevrolet/GMC/Buick/Saturn Traverse/Acadia/Enclave/Outlook | 2008-2016 | cuv | A | 34 | 13/11/10 | RESEARCHED | 4/6 | $9.06 | liftgate_mod; nav_radio | 66.8 |
| 33 | HYU-SONATA-6 | Hyundai Sonata/Optima | 2011-2014 | car-mid | A | 16 | 6/6/4 | RESEARCHED | 2/4 | $-4.91 | nav_radio; eps_motor | 66.6 |
| 34 | HON-ACCORD-7 | Honda Accord | 2003-2007 | car-mid | A | 32 | 10/9/13 | RESEARCHED | 5/7 | $35.29 | cluster; nav_radio | 66.3 |
| 35 | DOD-CALIBER-DART | Dodge/Jeep Caliber/Dart/Journey | 2008-2016 | car-compact | B | 15 | 6/5/4 | NOT RESEARCHED | 0/4 |  | nav_radio; tipm; hvac_control; master_switch | 66.1 |
| 36 | FOR-RANGER-3 | Ford Ranger/B-Series | 1998-2010 | truck-small | A | 15 | 5/4/6 | PARTIAL (some years outside researched range) | 4/6 | $5.95 | fourwd_switch; cluster | 66.1 |
| 37 | TOY-CAMRY-XV20 | Toyota Camry/Solara | 1997-2001 | car-mid | A | 15 | 5/7/3 | NOT RESEARCHED | 0/5 |  | master_switch; hvac_control; cluster; int_door_handle; glove_box | 66.1 |
| 38 | TOY-CAMRY-XV40 | Toyota Camry | 2007-2011 | car-mid | A | 15 | 7/1/7 | RESEARCHED | 5/5 | $17.49 |  | 66.1 |
| 39 | GM-GMT400 | Chevrolet/GMC C/K 1500-3500, Suburban, Tahoe, Yukon (OBS) | 1988-1999 | truck-full | A | 30 | 13/7/10 | NOT RESEARCHED | 0/7 |  | hvac_control; int_door_handle; cluster; glove_box; headlight_switch; console_lid; sun_visor | 65.7 |
| 40 | FOR-ESCAPE-2 | Ford Escape/Mariner/Tribute | 2008-2012 | cuv | A | 14 | 7/4/3 | PARTIAL (some years outside researched range) | 3/4 | $5.22 | apim | 65.6 |
| 41 | FOR-ESCAPE-3 | Ford Escape | 2013-2017 | cuv | A | 14 | 8/1/5 | RESEARCHED | 2/5 | $-11.86 | apim; liftgate_mod; hvac_control | 65.6 |
| 42 | DOD-DAKOTA-2 | Dodge Dakota/Durango | 1998-2003 | truck-small | B | 20 | 11/3/6 | NOT RESEARCHED | 0/5 |  | cluster; hvac_control; overhead_console; master_switch; int_door_handle | 65.4 |
| 43 | NIS-SENTRA-B16 | Nissan Sentra | 2007-2012 | car-compact | A | 26 | 10/9/7 | NOT RESEARCHED | 0/5 |  | hvac_control; master_switch; cluster; bcm; int_door_handle | 64.6 |
| 44 | NIS-MAXIMA-7 | Nissan Maxima | 2009-2013 | car-mid | C | 8 | 4/1/3 | NOT RESEARCHED | 0/5 |  | escl; nav_radio; amp; master_switch; hvac_control | 64.2 |
| 45 | CHR-LX | Chrysler/Dodge 300/Charger/Magnum | 2005-2010 | car-full | A | 24 | 11/5/8 | RESEARCHED | 3/5 | $11.16 | ign_skim; amp | 63.9 |
| 46 | DOD-NS-RS | Dodge/Chrysler Caravan/Grand Caravan/Town & Country | 1996-2007 | minivan | A | 24 | 12/5/7 | NOT RESEARCHED | 0/5 |  | slide_door_handle; slide_motor; overhead_console; hvac_control; master_switch | 63.9 |
| 47 | FOR-FUSION-1 | Ford Fusion | 2010-2012 | car-mid | B | 24 | 10/13/1 | PARTIAL (some years outside researched range) | 3/4 | $13.04 | apim | 63.9 |
| 48 | CHR-JS | Chrysler/Dodge Sebring/Avenger/200 | 2007-2014 | car-mid | B | 11 | 7/2/2 | NOT RESEARCHED | 0/3 |  | tipm; master_switch; hvac_control | 63.7 |
| 49 | HON-CIVIC-7 | Honda Civic | 2001-2005 | car-compact | A | 22 | 8/6/8 | RESEARCHED | 2/4 | $-1.98 | hvac_control; cluster | 63.2 |
| 50 | NIS-MURANO-Z51 | Nissan Murano | 2009-2014 | cuv | C | 7 | 4/3/0 | NOT RESEARCHED | 0/4 |  | escl; nav_radio; hvac_control; master_switch | 63.2 |
| 51 | VW-MK5 | Volkswagen Jetta/Golf/GTI/Rabbit Mk5-6 | 2006-2014 | car-compact | A | 22 | 10/6/6 | RESEARCHED | 3/5 | $1.29 | nav_radio; ign_cyl | 63.2 |
| 52 | HON-CIVIC-8 | Honda Civic | 2006-2010 | car-compact | A | 21 | 8/8/5 | RESEARCHED | 5/5 | $16.24 |  | 62.8 |
| 53 | HON-ACCORD-6 | Honda Accord | 1998-2002 | car-mid | A | 20 | 8/5/7 | NOT RESEARCHED | 0/5 |  | master_switch; hvac_control; cluster; int_door_handle; console_lid | 62.4 |
| 54 | BMW-E39-E60 | BMW 5 Series E39/E60 | 2000-2008 | car-lux | C | 6 | 4/0/2 | NOT RESEARCHED | 0/5 |  | cluster; hvac_control; frm; nav_radio; master_switch | 62.1 |
| 55 | JEEP-WK | Jeep Grand Cherokee/Commander | 2005-2009 | suv | B | 9 | 3/4/2 | PARTIAL (some years outside researched range) | 3/5 | $10.46 | tipm; hvac_control | 62.1 |
| 56 | HON-ACCORD-8 | Honda Accord/Crosstour | 2008-2012 | car-mid | A | 19 | 11/2/6 | RESEARCHED | 5/6 | $24.51 | nav_radio | 62.0 |
| 57 | NIS-VERSA-1 | Nissan Versa/Versa Note/Cube | 2008-2017 | car-compact | A | 19 | 9/8/2 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; nav_radio | 62.0 |
| 58 | GM-EQUINOX-1 | Chevrolet/Pontiac/Saturn Equinox/Torrent/Vue | 2003-2008 | cuv | B | 18 | 8/5/5 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; master_switch; int_door_handle | 61.6 |
| 59 | BMW-E46 | BMW 3 Series E46 | 1999-2004 | car-lux | B | 12 | 10/0/2 | RESEARCHED | 5/6 | $3.71 | cluster | 61.3 |
| 60 | VW-MK4 | Volkswagen Jetta/Golf/GTI Mk4 | 2000-2005 | car-compact | A | 5 | 1/2/2 | RESEARCHED | 4/5 | $57.18 | cluster | 60.8 |
| 61 | FOR-EDGE-1 | Ford Edge/MKX | 2007-2013 | cuv | B | 16 | 4/7/5 | PARTIAL (some years outside researched range) | 2/5 | $-8.07 | apim; liftgate_mod; hvac_control | 60.6 |
| 62 | FOR-F150-9 | Ford F-150/F-250/F-350 (OBS) | 1988-1996 | truck-full | A | 16 | 4/8/4 | NOT RESEARCHED | 0/5 |  | hvac_control; int_door_handle; cluster; headlight_switch; glove_box | 60.6 |
| 63 | NIS-ALTIMA-3 | Nissan Altima | 2003-2006 | car-mid | A | 7 | 1/1/5 | NOT RESEARCHED | 0/3 |  | master_switch; hvac_control; cluster | 60.2 |
| 64 | FOR-FUSION-0 | Ford Fusion/Milan/Zephyr | 2006-2009 | car-mid | B | 14 | 3/6/5 | NOT RESEARCHED | 0/4 |  | int_door_handle; master_switch; hvac_control; console_lid | 59.6 |
| 65 | VW-PASSAT-B5 | Volkswagen Passat B5 | 2001-2004 | car-mid | B | 4 | 2/2/0 | NOT RESEARCHED | 0/5 |  | cluster; hvac_control; int_door_handle; cupholder; master_switch | 59.2 |
| 66 | GM-JBODY | Chevrolet/Pontiac Cavalier/Sunfire | 1996-2005 | car-compact | A | 13 | 2/4/7 | NOT RESEARCHED | 0/3 |  | cluster; hvac_control; int_door_handle | 59.0 |
| 67 | NIS-SENTRA-B15 | Nissan Sentra | 2000-2006 | car-compact | A | 13 | 6/2/5 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; cluster | 59.0 |
| 68 | NIS-SENTRA-B17 | Nissan Sentra | 2013-2017 | car-compact | A | 12 | 2/4/6 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 58.3 |
| 69 | GM-GMT900 | Chevrolet/GMC Silverado/Sierra 1500 | 2007-2011 | truck-full | A | 5 | 3/0/2 | RESEARCHED | 10/11 | $15.66 | cluster | 57.8 |
| 70 | KIA-OPTIMA-3 | Kia Optima | 2012-2015 | car-mid | A | 5 | 1/0/4 | RESEARCHED | 1/3 | $3.08 | hvac_control; nav_radio | 57.8 |
| 71 | VOL-P2 | Volvo S60/S80/V70/XC70 | 2002-2009 | car-lux | C | 7 | 4/0/3 | NOT RESEARCHED | 0/4 |  | cluster; hvac_control; master_switch; throttle_body | 57.2 |
| 72 | GM-EPSILON-1 | Chevrolet/Pontiac/Saturn Malibu/Maxx/G6/Aura | 2004-2007 | car-mid | B | 10 | 3/2/5 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; cluster; eps_motor | 56.9 |
| 73 | HYU-ELANTRA-5 | Hyundai Elantra | 2011-2016 | car-compact | A | 10 | 9/0/1 | RESEARCHED | 2/4 | $5.26 | clockspring; eps_motor | 56.9 |
| 74 | GM-WBODY-OTHER | Buick Century/Regal | 1998-2005 | car-mid | B | 9 | 5/2/2 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; master_switch; int_door_handle | 56.1 |
| 75 | LIN-TOWNCAR | Lincoln Town Car | 1991-2006 | car-lux | C | 9 | 6/2/1 | NOT RESEARCHED | 0/5 |  | hvac_control; master_switch; cluster; keypad; seat_switch | 56.1 |
| 76 | MINI-R50-R56 | MINI Cooper/Hardtop/Clubman | 2003-2014 | car-compact | C | 9 | 2/5/2 | NOT RESEARCHED | 0/4 |  | frm; cluster; master_switch; hvac_control | 56.1 |
| 77 | TOY-SIENNA-XL20 | Toyota Sienna | 2004-2010 | minivan | B | 9 | 4/4/1 | RESEARCHED | 4/5 | $14.04 | slide_motor | 56.1 |
| 78 | GM-VAN | Chevrolet/GMC Express/Savana (and G-Series) | 1985-2007 | van | B | 19 | 8/7/4 | NOT RESEARCHED | 0/5 |  | int_door_handle; ext_door_handle; hvac_control; cluster; master_switch | 56.0 |
| 79 | FOR-ESERIES | Ford E-150/E-250/E-350 | 1992-2013 | van | B | 18 | 10/4/4 | NOT RESEARCHED | 0/5 |  | int_door_handle; ext_door_handle; hvac_control; master_switch; cluster | 55.6 |
| 80 | HYU-ACCENT | Hyundai/Kia Accent/Rio | 2006-2016 | car-compact | B | 18 | 9/5/4 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 55.6 |
| 81 | FOR-F150-11 | Ford F-150 | 2005-2008 | truck-full | A | 8 | 2/3/3 | RESEARCHED | 9/9 | $18.72 |  | 55.2 |
| 82 | FOR-RANGER-2 | Ford Ranger/B-Series | 1990-1997 | truck-small | B | 8 | 4/4/0 | NOT RESEARCHED | 0/4 |  | hvac_control; int_door_handle; cluster; glove_box | 55.2 |
| 83 | CHR-PT | Chrysler PT Cruiser | 2002-2008 | car-compact | B | 7 | 2/0/5 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; int_door_handle; cluster | 54.2 |
| 84 | RAM-BR | Dodge Ram 1500/2500/3500 | 1995-2001 | truck-full | A | 7 | 6/0/1 | NOT RESEARCHED | 0/6 |  | cluster; hvac_control; overhead_console; int_door_handle; glove_box; master_switch | 54.2 |
| 85 | FOR-SD-1 | Ford F-250/F-350 Super Duty | 1999-2005 | truck-full | B | 7 | 4/0/3 | RESEARCHED | 5/6 | $20.05 | fourwd_switch | 54.2 |
| 86 | HON-CIVIC-6 | Honda Civic/del Sol | 1996-2000 | car-compact | A | 7 | 0/3/4 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; int_door_handle; master_switch | 54.2 |
| 87 | MAZ-3-BK | Mazda Mazda3 | 2005-2008 | car-compact | B | 7 | 5/1/1 | RESEARCHED | 3/3 | $6.76 |  | 54.2 |
| 88 | JEEP-MK | Jeep Patriot/Compass | 2007-2016 | cuv | B | 15 | 9/3/3 | RESEARCHED | 2/3 | $-8.31 | nav_radio | 54.1 |
| 89 | GM-GMT900-SUV | Chevrolet/GMC/Cadillac Tahoe/Suburban/Yukon/Escalade | 2007-2012 | suv | B | 6 | 4/0/2 | RESEARCHED | 5/5 | $21.74 |  | 53.1 |
| 90 | GM-MALIBU-5 | Chevrolet Malibu/Classic | 1999-2004 | car-mid | A | 6 | 2/2/2 | NOT RESEARCHED | 0/4 |  | cluster; hvac_control; master_switch; int_door_handle | 53.1 |
| 91 | FOR-TAURUS-6 | Ford Taurus/MKS/Flex/MKT | 2009-2019 | car-full | C | 6 | 2/3/1 | NOT RESEARCHED | 0/4 |  | apim; hvac_control; master_switch; keypad | 53.1 |
| 92 | HYU-SONATA-7 | Hyundai Sonata | 2015-2016 | car-mid | A | 6 | 1/2/3 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 53.1 |
| 93 | MAZ-3-BL | Mazda Mazda3 | 2010-2013 | car-compact | B | 6 | 2/3/1 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; nav_radio | 53.1 |
| 94 | TOY-COROLLA-E110 | Toyota Corolla/Prizm | 1999-2002 | car-compact | A | 6 | 2/3/1 | NOT RESEARCHED | 0/3 |  | master_switch; hvac_control; cluster | 53.1 |
| 95 | FOR-FOCUS-2 | Ford Focus | 2008-2011 | car-compact | B | 13 | 7/3/3 | NOT RESEARCHED | 0/4 |  | apim; hvac_control; master_switch; int_door_handle | 53.0 |
| 96 | HON-ODYSSEY-3 | Honda Odyssey | 2006-2010 | minivan | B | 12 | 3/4/5 | RESEARCHED | 4/5 | $8.99 | slide_motor | 52.3 |
| 97 | JEEP-KL | Jeep Cherokee KL | 2014-2017 | cuv | B | 5 | 3/1/1 | NOT RESEARCHED | 0/4 |  | nav_radio; hvac_control; master_switch; liftgate_mod | 51.8 |
| 98 | TOY-COROLLA-E140 | Toyota Corolla/Matrix/Vibe | 2009-2013 | car-compact | A | 5 | 4/1/0 | PARTIAL (some years outside researched range) | 3/3 | $3.50 |  | 51.8 |
| 99 | TOY-HIGHLANDER-XU20 | Toyota Highlander | 2002-2006 | cuv | B | 5 | 0/4/1 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; amp; console_lid | 51.8 |
| 100 | CHR-JR | Chrysler/Dodge Sebring/Stratus/Cirrus | 1998-2005 | car-mid | B | 10 | 7/2/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 50.9 |
| 101 | HYU-SANTAFE-2 | Hyundai Santa Fe/Veracruz | 2007-2011 | cuv | B | 10 | 4/2/4 | RESEARCHED | 2/3 | $19.64 | hvac_control | 50.9 |
| 102 | JEEP-WJ | Jeep Grand Cherokee | 1999-2004 | suv | B | 10 | 5/3/2 | RESEARCHED | 4/5 | $12.80 | cluster | 50.9 |
| 103 | HON-CIVIC-9 | Honda Civic | 2012-2014 | car-compact | A | 4 | 1/2/1 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 50.2 |
| 104 | HON-CRV-3 | Honda CR-V | 2008-2011 | cuv | A | 4 | 2/1/1 | RESEARCHED | 5/5 | $61.40 |  | 50.2 |
| 105 | PON-GRANDPRIX | Pontiac Grand Prix | 2004-2008 | car-mid | B | 4 | 2/2/0 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; master_switch; int_door_handle | 50.2 |
| 106 | TOY-CAMRY-XV10 | Toyota Camry | 1993-1996 | car-mid | B | 4 | 2/0/2 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; cluster | 50.2 |
| 107 | GM-MALIBU-8 | Chevrolet Malibu/Regal/LaCrosse | 2013-2016 | car-mid | B | 9 | 3/4/2 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 50.1 |
| 108 | JEEP-KJ | Jeep Liberty/Nitro | 2003-2011 | suv | B | 9 | 3/3/3 | PARTIAL (some years outside researched range) | 3/4 | $9.01 | overhead_console | 50.1 |
| 109 | FOR-EXPLORER-4 | Ford Explorer/Mountaineer | 2006-2010 | suv | B | 9 | 3/2/4 | NOT RESEARCHED | 0/5 |  | overhead_console; hvac_control; master_switch; keypad; fourwd_switch | 50.1 |
| 110 | HON-ODYSSEY-2 | Honda Odyssey | 2000-2004 | minivan | B | 9 | 4/1/4 | NOT RESEARCHED | 0/4 |  | slide_door_handle; slide_motor; hvac_control; master_switch | 50.1 |
| 111 | HON-PILOT-1 | Honda Pilot | 2004-2007 | suv | B | 9 | 3/2/4 | PARTIAL (some years outside researched range) | 4/4 | $9.03 |  | 50.1 |
| 112 | HYU-ELANTRA-3 | Hyundai Elantra | 2001-2006 | car-compact | B | 9 | 3/3/3 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 50.1 |
| 113 | KIA-FORTE-SOUL | Kia Forte/Soul/Spectra | 2009-2019 | car-compact | B | 9 | 4/3/2 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; nav_radio | 50.1 |
| 114 | FOR-EXPEDITION-2 | Ford Expedition | 2003-2006 | suv | B | 8 | 3/3/2 | RESEARCHED | 2/5 | $14.48 | console_lid; hvac_control; fourwd_switch | 49.2 |
| 115 | HYU-ELANTRA-4 | Hyundai Elantra | 2009-2010 | car-compact | B | 8 | 3/2/3 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; clockspring | 49.2 |
| 116 | HYU-SONATA-5 | Hyundai Sonata | 2007-2010 | car-mid | B | 8 | 5/0/3 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; cluster | 49.2 |
| 117 | NIS-MAXIMA-5 | Nissan Maxima/I30 | 1996-2003 | car-mid | B | 8 | 4/1/3 | NOT RESEARCHED | 0/4 |  | cluster; hvac_control; amp; master_switch | 49.2 |
| 118 | VW-PASSAT-NMS | Volkswagen Passat NMS | 2012-2017 | car-mid | B | 8 | 4/4/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 49.2 |
| 119 | TOY-CAMRY-XV50 | Toyota Camry | 2012-2012 | car-mid | A | 1 | 0/1/0 | RESEARCHED | 3/4 | $45.56 | nav_radio | 48.4 |
| 120 | FOR-EXPLORER-5 | Ford Explorer | 2012-2014 | suv | A | 3 | 2/1/0 | RESEARCHED | 3/6 | $41.69 | apim; liftgate_mod; hvac_control | 48.3 |
| 121 | INF-G37-V36 | Infiniti G37/G25/Q40 | 2008-2012 | car-lux | C | 3 | 2/0/1 | RESEARCHED | 2/4 |  | escl; nav_radio | 48.3 |
| 122 | NIS-ROGUE-2 | Nissan Rogue/Rogue Sport | 2015-2017 | cuv | A | 3 | 1/1/1 | NOT RESEARCHED | 0/4 |  | nav_radio; hvac_control; master_switch; cargo_cover | 48.3 |
| 123 | TOY-HIGHLANDER-XU40 | Toyota Highlander | 2008-2012 | cuv | B | 3 | 1/2/0 | RESEARCHED | 4/4 | $23.62 |  | 48.3 |
| 124 | TOY-RAV4-XA30 | Toyota RAV4 | 2008-2011 | cuv | B | 3 | 0/2/1 | RESEARCHED | 5/5 | $68.12 |  | 48.3 |
| 125 | HYU-TUCSON-SPORTAGE | Hyundai/Kia Tucson/Sportage | 2005-2013 | cuv | B | 7 | 2/3/2 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 48.2 |
| 126 | JEEP-XJ | Jeep Cherokee XJ | 1985-2000 | suv | B | 7 | 5/2/0 | NOT RESEARCHED | 0/6 |  | hvac_control; overhead_console; cluster; int_door_handle; glove_box; console_lid | 48.2 |
| 127 | MAZ-6-1 | Mazda Mazda6 | 2003-2012 | car-mid | C | 7 | 5/1/1 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; amp | 48.2 |
| 128 | TOY-AVALON-3 | Toyota Avalon | 2005-2008 | car-full | C | 7 | 2/1/4 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; nav_radio; amp | 48.2 |
| 129 | VOL-XC90-1 | Volvo XC90 | 2003-2011 | suv | C | 7 | 2/0/5 | RESEARCHED | 3/4 | $21.61 | cluster | 48.2 |
| 130 | FOR-TAURUS-5 | Ford Taurus/Five Hundred/Freestyle/Sable | 2005-2009 | car-full | C | 14 | 9/2/3 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; keypad | 47.6 |
| 131 | ACU-TL-2 | Acura TL/CL | 2000-2003 | car-lux | C | 4 | 2/1/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 47.2 |
| 132 | CHE-LUMINA-MC | Chevrolet Lumina/Monte Carlo | 1992-1999 | car-mid | C | 6 | 1/4/1 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 47.1 |
| 133 | INF-G35-V35 | Infiniti G35/FX35 | 2004-2007 | car-lux | C | 6 | 1/1/4 | PARTIAL (some years outside researched range) | 3/4 |  | nav_radio | 47.1 |
| 134 | LEX-ES-XV30 | Lexus ES300/ES330 | 2002-2005 | car-lux | C | 6 | 1/3/2 | NOT RESEARCHED | 0/5 |  | master_switch; hvac_control; amp; nav_radio; sun_visor | 47.1 |
| 135 | MAZ-CX9-1 | Mazda CX-9/CX-7 | 2007-2011 | cuv | C | 6 | 1/2/3 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 47.1 |
| 136 | NIS-SENTRA-OLD | Nissan Sentra | 1990-1998 | car-compact | B | 6 | 0/3/3 | NOT RESEARCHED | 0/1 |  | hvac_control | 47.1 |
| 137 | CAD-CTS-1 | Cadillac CTS/STS/SRX | 2004-2008 | car-lux | C | 12 | 4/5/3 | NOT RESEARCHED | 0/5 |  | hvac_control; amp; nav_radio; master_switch; int_door_handle | 46.3 |
| 138 | HON-ACCORD-9 | Honda Accord | 2014-2014 | car-mid | A | 2 | 1/1/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 45.9 |
| 139 | LEX-RX-XU30 | Lexus RX330/RX350 | 2004-2005 | cuv | B | 2 | 0/1/1 | RESEARCHED | 4/4 | $17.90 |  | 45.9 |
| 140 | TOY-COROLLA-E170 | Toyota Corolla | 2014-2015 | car-compact | A | 2 | 1/0/1 | NOT RESEARCHED | 0/3 |  | nav_radio; master_switch; hvac_control | 45.9 |
| 141 | TOY-SIENNA-XL30 | Toyota Sienna | 2013-2013 | minivan | B | 2 | 0/2/0 | RESEARCHED | 2/3 | $49.69 | slide_motor | 45.9 |
| 142 | GM-HBODY | Buick LeSabre | 1997-2005 | car-full | B | 5 | 2/0/3 | NOT RESEARCHED | 0/5 |  | hvac_control; cluster; seat_switch; int_door_handle; master_switch | 45.8 |
| 143 | GM-S10-1 | Chevrolet/GMC S-10/S-15 (1st gen) | 1988-1993 | truck-small | B | 5 | 3/1/1 | NOT RESEARCHED | 0/3 |  | hvac_control; int_door_handle; cluster | 45.8 |
| 144 | CHR-200-2 | Chrysler 200 | 2015-2016 | car-mid | C | 5 | 3/2/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 45.8 |
| 145 | FOR-MUSTANG-S197 | Ford Mustang | 2005-2008 | car-sport | B | 5 | 4/1/0 | RESEARCHED | 5/5 | $28.54 |  | 45.8 |
| 146 | HON-CRV-1 | Honda CR-V | 1998-2001 | cuv | B | 5 | 3/0/2 | NOT RESEARCHED | 0/3 |  | cargo_table; hvac_control; master_switch | 45.8 |
| 147 | NIS-PATHFINDER-R52 | Nissan Pathfinder/QX60 | 2013-2016 | suv | C | 5 | 3/1/1 | NOT RESEARCHED | 0/4 |  | nav_radio; hvac_control; master_switch; liftgate_mod | 45.8 |
| 148 | KIA-SORENTO | Kia Sorento | 2006-2017 | suv | B | 5 | 3/2/0 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; nav_radio | 45.8 |
| 149 | LEX-ES-XV40 | Lexus ES350 | 2007-2009 | car-lux | C | 5 | 3/0/2 | RESEARCHED | 2/3 | $4.71 | nav_radio | 45.8 |
| 150 | NIS-TITAN-ARMADA | Nissan Titan/Armada | 2004-2008 | truck-full | C | 5 | 1/1/3 | NOT RESEARCHED | 0/4 |  | console_lid; hvac_control; master_switch; overhead_console | 45.8 |
| 151 | TOY-AVALON-2 | Toyota Avalon | 2001-2004 | car-full | C | 5 | 2/1/2 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; amp; master_switch | 45.8 |
| 152 | TOY-COROLLA-OLD | Toyota Corolla (pre-1998) | 1988-1997 | car-compact | B | 5 | 1/2/2 | NOT RESEARCHED | 0/1 |  | hvac_control | 45.8 |
| 153 | MAZ-3-BM | Mazda Mazda3 | 2014-2014 | car-compact | B | 1 | 1/0/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 45.4 |
| 154 | GM-SMALL | Chevrolet Aveo/Sonic/Spark | 2005-2015 | car-compact | C | 10 | 5/3/2 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 44.9 |
| 155 | DOD-DURANGO-2 | Dodge Durango/Dakota/Aspen | 2004-2011 | suv | C | 10 | 4/6/0 | PARTIAL (some years outside researched range) | 2/4 | $-4.40 | overhead_console; cluster | 44.9 |
| 156 | DOD-VAN-B | Dodge Ram Van/Wagon (B-series) | 1987-2002 | van | C | 10 | 3/1/6 | NOT RESEARCHED | 0/3 |  | hvac_control; int_door_handle; cluster | 44.9 |
| 157 | NIS-MAXIMA-6 | Nissan Maxima | 2004-2008 | car-mid | C | 10 | 4/4/2 | NOT RESEARCHED | 0/4 |  | master_switch; hvac_control; amp; nav_radio | 44.9 |
| 158 | SUB-OUTBACK-4 | Subaru Outback/Legacy | 2010-2014 | car-mid | C | 10 | 5/4/1 | RESEARCHED | 4/4 | $18.17 |  | 44.9 |
| 159 | DOD-NEON | Dodge Neon | 2000-2005 | car-compact | C | 4 | 2/2/0 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 44.2 |
| 160 | JEEP-ZJ | Jeep Grand Cherokee ZJ | 1993-1998 | suv | B | 4 | 2/0/2 | NOT RESEARCHED | 0/4 |  | overhead_console; hvac_control; cluster; master_switch | 44.2 |
| 161 | TOY-AVALON-1 | Toyota Avalon | 1996-1999 | car-full | C | 4 | 3/0/1 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 44.2 |
| 162 | TOY-TACOMA-N140 | Toyota Tacoma/T100/Pickup | 1991-2000 | truck-small | B | 4 | 2/1/1 | NOT RESEARCHED | 0/4 |  | hvac_control; int_door_handle; cluster; glove_box | 44.2 |
| 163 | TOY-PRIUS-XW30 | Toyota Prius | 2010-2014 | car-compact | B | 4 | 1/2/1 | PARTIAL (some years outside researched range) | 3/5 | $14.76 | cluster; nav_radio | 44.2 |
| 164 | MAZ-626-PROTEGE | Mazda 626/Protege/Millenia | 1993-2002 | car-compact | C | 8 | 3/1/4 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 43.2 |
| 165 | MB-W211 | Mercedes-Benz E-Class W210/W211 | 1997-2006 | car-lux | C | 8 | 3/1/4 | NOT RESEARCHED | 0/5 |  | master_switch; hvac_control; int_door_handle; nav_radio; cupholder | 43.2 |
| 166 | SCI-TC-XB | Scion tC/xB | 2005-2015 | car-compact | C | 8 | 6/1/1 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; cluster; shift_knob | 43.2 |
| 167 | GM-K2XX | Chevrolet/GMC Silverado/Sierra 1500 | 2014-2014 | truck-full | A | 1 | 1/0/0 | RESEARCHED | 3/3 | $22.40 |  | 42.4 |
| 168 | FOR-F150-12 | Ford F-150 | 2012-2012 | truck-full | A | 1 | 0/1/0 | RESEARCHED | 8/9 | $17.48 | apim | 42.4 |
| 169 | FOR-SD-2 | Ford F-250/F-350 Super Duty | 2010-2010 | truck-full | B | 1 | 1/0/0 | RESEARCHED | 4/4 | $80.66 |  | 42.4 |
| 170 | NIS-FRONTIER-D40 | Nissan Frontier/Xterra | 2005-2005 | truck-small | B | 1 | 0/0/1 | RESEARCHED | 4/4 | $22.66 |  | 42.4 |
| 171 | TOY-4RUNNER-N210 | Toyota 4Runner | 2005-2005 | suv | B | 1 | 0/0/1 | RESEARCHED | 4/4 | $33.17 |  | 42.4 |
| 172 | GM-MALIBU-9 | Chevrolet Malibu | 2017-2019 | car-mid | B | 3 | 0/3/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 42.3 |
| 173 | FOR-MUSTANG-SN95 | Ford Mustang | 1995-2001 | car-sport | B | 3 | 1/1/1 | NOT RESEARCHED | 0/5 |  | hvac_control; console_lid; master_switch; cluster; int_door_handle | 42.3 |
| 174 | HON-ACCORD-5 | Honda Accord | 1994-1997 | car-mid | B | 3 | 1/0/2 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 42.3 |
| 175 | HON-CRV-2 | Honda CR-V | 2002-2004 | cuv | B | 3 | 1/1/1 | RESEARCHED | 4/4 | $31.27 |  | 42.3 |
| 176 | HON-PILOT-2 | Honda Pilot | 2009-2010 | suv | B | 3 | 1/1/1 | RESEARCHED | 4/4 | $52.59 |  | 42.3 |
| 177 | NIS-MURANO-Z50 | Nissan Murano | 2003-2006 | cuv | C | 3 | 1/0/2 | RESEARCHED | 2/4 | $-4.50 | nav_radio; amp | 42.3 |
| 178 | NIS-PATHFINDER-R51 | Nissan Pathfinder | 2005-2011 | suv | C | 3 | 0/2/1 | RESEARCHED | 2/2 | $5.91 |  | 42.3 |
| 179 | VW-MK7 | Volkswagen Jetta/Golf | 2016-2016 | car-compact | B | 3 | 0/2/1 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 42.3 |
| 180 | CAD-DEVILLE | Cadillac DeVille/Seville | 1994-2005 | car-lux | C | 7 | 2/0/5 | NOT RESEARCHED | 0/4 |  | cluster; hvac_control; seat_switch; master_switch | 42.2 |
| 181 | FOR-WINDSTAR | Ford Windstar/Freestar/Monterey | 1995-2006 | minivan | C | 7 | 4/1/2 | NOT RESEARCHED | 0/4 |  | slide_door_handle; hvac_control; overhead_console; master_switch | 42.2 |
| 182 | HON-FIT-1 | Honda Fit | 2007-2011 | car-compact | C | 7 | 4/2/1 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; int_door_handle | 42.2 |
| 183 | ACU-TL-3 | Acura TL | 2004-2006 | car-lux | C | 6 | 2/0/4 | RESEARCHED | 3/5 | $14.85 | nav_radio; amp | 41.1 |
| 184 | AUD-A4-B8 | Audi A4/A5 B8 | 2009-2016 | car-lux | C | 6 | 3/0/3 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 41.1 |
| 185 | LIN-MKZ-MKS-MKX | Lincoln MKZ/MKS/MKX/MKT | 2009-2014 | car-lux | C | 6 | 3/3/0 | NOT RESEARCHED | 0/4 |  | amp; hvac_control; apim; master_switch | 41.1 |
| 186 | MB-W203 | Mercedes-Benz C-Class W203/W204 | 2002-2009 | car-lux | C | 6 | 2/2/2 | PARTIAL (some years outside researched range) | 3/5 | $12.46 | nav_radio; cluster | 41.1 |
| 187 | SUB-FORESTER-2 | Subaru Forester | 2003-2008 | cuv | C | 6 | 3/1/2 | NOT RESEARCHED | 0/5 |  | hvac_control; master_switch; cargo_cover; cluster; console_lid | 41.1 |
| 188 | VW-PASSAT-B6 | Volkswagen Passat B6/CC | 2006-2010 | car-mid | C | 6 | 3/2/1 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 41.1 |
| 189 | AUD-A4-B5 | Audi A4 B5 | 1997-1997 | car-lux | D | 1 | 0/1/0 | NOT RESEARCHED | 0/2 |  | cluster; hvac_control | 40.4 |
| 190 | GM-UPLANDER | Chevrolet/Pontiac/Buick Uplander/Montana/Terraza | 2005-2008 | minivan | C | 2 | 2/0/0 | NOT RESEARCHED | 0/3 |  | slide_motor; hvac_control; overhead_console | 39.9 |
| 191 | HON-CIVIC-OLD | Honda Civic (pre-1996) | 1993-1994 | car-compact | B | 2 | 0/1/1 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 39.9 |
| 192 | TOY-SIENNA-XL10 | Toyota Sienna | 2002-2002 | minivan | C | 2 | 1/1/0 | NOT RESEARCHED | 0/3 |  | slide_door_handle; hvac_control; master_switch | 39.9 |
| 193 | ACU-TSX | Acura TSX/RSX | 2004-2012 | car-lux | C | 5 | 2/3/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 39.8 |
| 194 | ACU-TL-4 | Acura TL | 2009-2012 | car-lux | C | 5 | 2/1/2 | NOT RESEARCHED | 0/3 |  | nav_radio; master_switch; hvac_control | 39.8 |
| 195 | SUB-OUTBACK-3 | Subaru Outback/Legacy | 2006-2008 | car-mid | C | 5 | 1/3/1 | NOT RESEARCHED | 0/4 |  | hvac_control; master_switch; cargo_cover; console_lid | 39.8 |
| 196 | VW-BEETLE-1 | Volkswagen New Beetle | 1998-2008 | car-compact | C | 5 | 2/2/1 | RESEARCHED | 2/3 | $-0.47 | cluster | 39.8 |
| 197 | BUI-PARKAVE | Buick Park Avenue | 1998-2004 | car-full | D | 4 | 2/0/2 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; seat_switch | 39.2 |
| 198 | HYU-AZERA-GENESIS | Hyundai Azera/Genesis | 2006-2013 | car-lux | D | 9 | 2/3/4 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; amp | 39.1 |
| 199 | AUD-A4-B67 | Audi A4 B6/B7 | 2004-2008 | car-lux | C | 4 | 2/0/2 | RESEARCHED | 3/3 | $5.80 |  | 38.2 |
| 200 | GM-ASTRO | Chevrolet/GMC Astro/Safari | 1992-2003 | van | C | 4 | 1/2/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; int_door_handle | 38.2 |
| 201 | FOR-EXPEDITION-3 | Ford Expedition | 2008-2011 | suv | C | 4 | 1/1/2 | NOT RESEARCHED | 0/4 |  | console_lid; overhead_console; hvac_control; master_switch | 38.2 |
| 202 | NIS-PATHFINDER-R50 | Nissan Pathfinder/QX4 | 1998-2002 | suv | C | 4 | 1/2/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 38.2 |
| 203 | NIS-XTERRA-1 | Nissan Xterra/Frontier | 2002-2003 | suv | C | 4 | 3/1/0 | NOT RESEARCHED | 0/4 |  | hvac_control; cluster; overhead_console; master_switch | 38.2 |
| 204 | SUB-IMPREZA-4 | Subaru Impreza/Crosstrek | 2012-2015 | car-compact | C | 4 | 2/2/0 | PARTIAL (some years outside researched range) | 0/4 | $9.67 | nav_radio; hvac_control; master_switch; cargo_cover | 38.2 |
| 205 | SUB-OUTBACK-2 | Subaru Outback/Legacy | 2000-2003 | car-mid | C | 4 | 1/0/3 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 38.2 |
| 206 | TOY-YARIS-ECHO | Toyota/Scion Echo/Yaris/xA | 2002-2012 | car-compact | C | 4 | 2/1/1 | NOT RESEARCHED | 0/3 |  | cluster; hvac_control; master_switch | 38.2 |
| 207 | TOY-TUNDRA-1 | Toyota Tundra/Sequoia | 2003-2007 | truck-full | C | 4 | 1/2/1 | NOT RESEARCHED | 0/5 |  | int_door_handle; hvac_control; console_lid; overhead_console; master_switch | 38.2 |
| 208 | MAZ-5 | Mazda Mazda5 | 2009-2012 | minivan | D | 3 | 1/1/1 | NOT RESEARCHED | 0/2 |  | slide_door_handle; hvac_control | 37.3 |
| 209 | BUI-LACROSSE-1 | Buick LaCrosse | 2006-2006 | car-mid | C | 1 | 0/1/0 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 36.4 |
| 210 | FOR-EXPEDITION-1 | Ford Expedition/Navigator | 2000-2000 | suv | B | 1 | 1/0/0 | NOT RESEARCHED | 0/5 |  | overhead_console; fourwd_switch; hvac_control; master_switch; console_lid | 36.4 |
| 211 | TOY-TACOMA-N200 | Toyota Tacoma | 2005-2005 | truck-small | B | 1 | 0/0/1 | RESEARCHED | 8/8 | $86.41 |  | 36.4 |
| 212 | ACU-MDX-1 | Acura MDX | 2001-2004 | suv | C | 3 | 1/2/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 36.3 |
| 213 | BUI-ENCORE-1 | Buick Encore/Trax | 2013-2015 | cuv | C | 3 | 2/1/0 | NOT RESEARCHED | 0/3 |  | nav_radio; hvac_control; master_switch | 36.3 |
| 214 | HYU-SANTAFE-1 | Hyundai Santa Fe | 2004-2006 | cuv | C | 3 | 2/1/0 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 36.3 |
| 215 | KIA-OPTIMA-OLD | Kia Optima | 2004-2005 | car-mid | C | 3 | 1/1/1 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 36.3 |
| 216 | KIA-SOUL-1 | Kia Soul | 2010-2012 | car-compact | C | 3 | 0/3/0 | RESEARCHED | 2/2 | $7.06 |  | 36.3 |
| 217 | SUB-FORESTER-3 | Subaru Forester | 2009-2010 | cuv | C | 3 | 1/1/1 | RESEARCHED | 3/4 | $17.46 | hvac_control | 36.3 |
| 218 | BMW-E65 | BMW 7 Series E65/E66 | 2002-2008 | car-lux | D | 6 | 6/0/0 | NOT RESEARCHED | 0/3 |  | nav_radio; frm; master_switch | 36.1 |
| 219 | VOL-850 | Volvo 850/S70/V70 | 1995-1999 | car-lux | D | 6 | 2/2/2 | NOT RESEARCHED | 0/2 |  | cluster; hvac_control | 36.1 |
| 220 | BUI-LUCERNE | Buick Lucerne | 2007-2008 | car-full | D | 2 | 0/0/2 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 34.9 |
| 221 | PON-AZTEK | Pontiac/Buick Aztek/Rendezvous | 2003-2005 | cuv | D | 2 | 1/1/0 | NOT RESEARCHED | 0/3 |  | hvac_control; console_lid; cluster | 34.9 |
| 222 | FOR-SPORTTRAC-1 | Ford Explorer Sport Trac | 2001-2001 | truck-small | D | 2 | 1/0/1 | NOT RESEARCHED | 0/3 |  | overhead_console; fourwd_switch; hvac_control | 34.9 |
| 223 | FOR-TRANSITCONNECT-1 | Ford Transit Connect | 2010-2011 | van | D | 2 | 2/0/0 | NOT RESEARCHED | 0/3 |  | ext_door_handle; hvac_control; master_switch | 34.9 |
| 224 | TOY-SOLARA-2 | Toyota Camry Solara | 2006-2008 | car-mid | D | 2 | 0/1/1 | NOT RESEARCHED | 0/3 |  | hvac_control; master_switch; amp | 34.9 |
| 225 | LEX-GS-3 | Lexus GS300/GS350/GS430 | 2006-2007 | car-lux | D | 5 | 3/1/1 | NOT RESEARCHED | 0/4 |  | nav_radio; amp; master_switch; hvac_control | 34.8 |
| 226 | NIS-QUEST-1 | Nissan/Mercury Quest/Villager | 1994-2000 | minivan | D | 5 | 2/3/0 | NOT RESEARCHED | 0/3 |  | hvac_control; overhead_console; master_switch | 34.8 |
| 227 | MIT-ECLIPSE-4 | Mitsubishi Eclipse/Galant | 2006-2011 | car-sport | D | 5 | 1/3/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; master_switch | 34.8 |
| 228 | ACU-MDX-2 | Acura MDX | 2007-2011 | suv | C | 2 | 1/1/0 | RESEARCHED | 2/3 | $25.12 | nav_radio | 33.9 |
| 229 | BMW-E53-E70 | BMW X5/X3 | 2005-2010 | suv | C | 2 | 1/1/0 | NOT RESEARCHED | 0/4 |  | master_switch; hvac_control; nav_radio; cluster | 33.9 |
| 230 | GM-COLORADO-1 | Chevrolet/GMC Colorado/Canyon | 2005-2006 | truck-small | C | 2 | 1/1/0 | RESEARCHED | 3/5 | $9.37 | cluster; fourwd_switch | 33.9 |
| 231 | DOD-DAKOTA-1 | Dodge Dakota | 1994-1994 | truck-small | C | 2 | 1/0/1 | NOT RESEARCHED | 0/2 |  | hvac_control; int_door_handle | 33.9 |
| 232 | FOR-EXPLORER-1 | Ford Explorer/Navajo | 1992-1994 | suv | C | 2 | 0/1/1 | NOT RESEARCHED | 0/2 |  | overhead_console; hvac_control | 33.9 |
| 233 | HON-ACCORD-4 | Honda Accord | 1990-1991 | car-mid | C | 2 | 0/0/2 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 33.9 |
| 234 | HON-ELEMENT | Honda Element | 2003-2008 | cuv | C | 2 | 1/0/1 | RESEARCHED | 3/3 | $38.37 |  | 33.9 |
| 235 | LEX-IS-2 | Lexus IS250/IS350 | 2008-2012 | car-lux | C | 2 | 0/2/0 | NOT RESEARCHED | 0/3 |  | nav_radio; master_switch; hvac_control | 33.9 |
| 236 | NIS-ALTIMA-OLD | Nissan Altima | 1996-2000 | car-mid | C | 2 | 0/0/2 | NOT RESEARCHED | 0/1 |  | hvac_control | 33.9 |
| 237 | TOY-4RUNNER-N180 | Toyota 4Runner | 1998-2002 | suv | C | 2 | 1/1/0 | NOT RESEARCHED | 0/5 |  | hvac_control; cluster; int_door_handle; console_lid; master_switch | 33.9 |
| 238 | AUD-A6-C5C6 | Audi A6/allroad | 2000-2008 | car-lux | D | 4 | 3/0/1 | NOT RESEARCHED | 0/3 |  | hvac_control; cluster; nav_radio | 33.2 |
| 239 | HYU-VERACRUZ | Hyundai Veracruz | 2008-2011 | cuv | D | 4 | 1/0/3 | NOT RESEARCHED | 0/2 |  | hvac_control; master_switch | 33.2 |
| 240 | NIS-350Z | Nissan 350Z/G35 coupe | 2005-2005 | car-sport | D | 1 | 0/0/1 | NOT RESEARCHED | 0/3 |  | hvac_control; console_lid; master_switch | 31.4 |
| 241 | PON-BONNEVILLE | Pontiac Bonneville | 2004-2004 | car-full | D | 1 | 0/1/0 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 31.4 |
| 242 | TOY-RAV4-OLD | Toyota RAV4 | 1997-1997 | cuv | D | 1 | 1/0/0 | NOT RESEARCHED | 0/2 |  | spare_cover; hvac_control | 31.4 |
| 243 | GM-CAMARO-4 | Chevrolet/Pontiac Camaro/Firebird | 1995-1995 | car-sport | C | 1 | 1/0/0 | NOT RESEARCHED | 0/4 |  | console_lid; hvac_control; int_door_handle; cluster | 30.4 |
| 244 | SUB-IMPREZA-2 | Subaru Impreza/WRX | 2006-2006 | car-compact | C | 1 | 1/0/0 | NOT RESEARCHED | 0/5 |  | hvac_control; cluster; shift_knob; console_lid; master_switch | 30.4 |
| 245 | SUB-IMPREZA-3 | Subaru Impreza/WRX | 2008-2008 | car-compact | C | 1 | 0/0/1 | RESEARCHED | 3/5 | $9.67 | cluster; console_lid | 30.4 |
| 246 | SUB-LEGACY-6 | Subaru Legacy/Outback | 2017-2017 | car-mid | C | 1 | 0/1/0 | NOT RESEARCHED | 0/2 |  | nav_radio; hvac_control | 30.4 |
| 247 | BMW-E53 | BMW X5 E53 | 2004-2006 | suv | D | 2 | 0/1/1 | RESEARCHED | 2/2 | $24.91 |  | 28.9 |
| 248 | CHE-CAPTIVA | Chevrolet Captiva Sport | 2012-2014 | cuv | D | 2 | 1/1/0 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 28.9 |
| 249 | LEX-LS | Lexus LS400/LS430/LS460 | 1998-2007 | car-lux | D | 2 | 2/0/0 | NOT RESEARCHED | 0/4 |  | nav_radio; amp; master_switch; hvac_control | 28.9 |
| 250 | SUB-FORESTER-1 | Subaru Forester | 2002-2002 | cuv | D | 2 | 1/1/0 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 28.9 |
| 251 | SUB-LEGACY-OLD | Subaru Legacy | 1996-1998 | car-mid | D | 2 | 1/0/1 | NOT RESEARCHED | 0/1 |  | hvac_control | 28.9 |
| 252 | VW-TOUAREG-1 | Volkswagen Touareg | 2004-2004 | suv | D | 2 | 2/0/0 | NOT RESEARCHED | 0/3 |  | hvac_control; nav_radio; master_switch | 28.9 |
| 253 | MB-W163 | Mercedes-Benz ML W163 | 2003-2003 | suv | D | 1 | 1/0/0 | RESEARCHED | 3/3 | $32.49 |  | 25.4 |
| 254 | MB-W164 | Mercedes-Benz ML/GL W164 | 2006-2006 | suv | D | 1 | 1/0/0 | RESEARCHED | 2/3 | $20.98 | nav_radio | 25.4 |
| 255 | SUB-IMPREZA-1 | Subaru Impreza | 1993-1993 | car-compact | D | 1 | 1/0/0 | NOT RESEARCHED | 0/2 |  | hvac_control; cluster | 25.4 |
| 256 | LT-BUIC-REGAL | Buick Regal | 1984-2012 | long-tail |  | 4 | 3/1/0 | NOT RESEARCHED | 0/0 |  |  | 22.2 |
| 257 | LT-FORD-F100 | Ford F-100 | 1981-1983 | classic |  | 3 | 1/1/1 | NOT RESEARCHED | 0/0 |  |  | 20.3 |
| 258 | LT-NISS-PICKUP | Nissan Pickup | 1988-1995 | long-tail |  | 3 | 0/0/3 | NOT RESEARCHED | 0/0 |  |  | 20.3 |
| 259 | LT-BMW-328I | Bmw 328i | 1996-1996 | long-tail |  | 2 | 0/0/2 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 260 | LT-BMW-525I | Bmw 525i | 1990-1990 | long-tail |  | 2 | 0/0/2 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 261 | LT-BMW-535I | Bmw 535i | 2011-2011 | long-tail |  | 2 | 2/0/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 262 | LT-BUIC-LACROSSE | Buick LaCrosse | 2010-2010 | long-tail |  | 2 | 0/1/1 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 263 | LT-CHEV-IMPALA | Chevrolet Impala | 1969-1970 | classic |  | 2 | 0/0/2 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 264 | LT-CHRY-CONCORDE | Chrysler Concorde | 1998-2002 | long-tail |  | 2 | 2/0/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 265 | LT-FORD-E150 | Ford E-150 | 1976-1989 | classic |  | 2 | 2/0/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 266 | LT-FORD-ESCORT | Ford Escort | 1996-2002 | long-tail |  | 2 | 1/1/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 267 | LT-FORD-F250 | Ford F-250 | 1986-1997 | long-tail |  | 2 | 2/0/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 268 | LT-INFI-J30 | Infiniti J30 | 1996-1997 | long-tail |  | 2 | 1/0/1 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 269 | LT-KIA-OPTIMA | Kia Optima | 2018-2019 | long-tail |  | 2 | 1/1/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 270 | LT-LEXU-ES | Lexus ES | 1994-1995 | long-tail |  | 2 | 1/0/1 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 271 | LT-LINC-CONTINENTAL | Lincoln Continental | 1979-2001 | long-tail |  | 2 | 0/0/2 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 272 | LT-MERC-METRIS | Mercedes-Benz Metris | 2022-2022 | long-tail |  | 2 | 2/0/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 273 | LT-MERC-COUGAR | Mercury Cougar | 1995-1996 | long-tail |  | 2 | 1/0/1 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 274 | LT-SATU-SL2 | Saturn SL2 | 1994-2002 | long-tail |  | 2 | 1/1/0 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 275 | LT-VOLK-BEETLE | Volkswagen Beetle | 1971-1974 | classic |  | 2 | 1/0/1 | NOT RESEARCHED | 0/0 |  |  | 17.9 |
| 276 | LT-ACUR-CL | Acura CL | 1997-1997 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 277 | LT-ACUR-INTEGRA | Acura Integra | 1991-1991 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 278 | LT-AUDI-A6 | Audi A6 | 2015-2015 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 279 | LT-BMW-645CI | Bmw 645Ci | 2005-2005 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 280 | LT-BMW-X1 | Bmw X1 | 2014-2014 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 281 | LT-BUIC-RIVIERA | Buick Riviera | 1984-1984 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 282 | LT-BUIC-ROADMASTER | Buick Roadmaster | 1995-1995 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 283 | LT-CADI-BROUGHAM | Cadillac Brougham | 1990-1990 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 284 | LT-CADI-CATERA | Cadillac Catera | 2000-2000 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 285 | LT-CADI-COMMERCIALCH | Cadillac Commercial Chassis | 1998-1998 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 286 | LT-CADI-DTS | Cadillac DTS | 2006-2006 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 287 | LT-CADI-FLEETWOOD | Cadillac Fleetwood | 1996-1996 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 288 | LT-CADI-SRX | Cadillac SRX | 2012-2012 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 289 | LT-CHEV-C1500 | Chevrolet C1500 | 1979-1979 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 290 | LT-CHEV-C30 | Chevrolet c30 | 1980-1980 | classic |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 291 | LT-CHEV-CAMARO | Chevrolet Camaro | 1991-1991 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 292 | LT-CHEV-CAVALIER | Chevrolet Cavalier | 1989-1989 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 293 | LT-CHEV-CRUZE | Chevrolet Cruze | 2017-2017 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 294 | LT-CHEV-MONTECARLO | Chevrolet Monte Carlo | 1977-1977 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 295 | LT-CHEV-PSERIES | Chevrolet P - Series | 1987-1987 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 296 | LT-CHEV-VAN | Chevrolet VAN | 1974-1974 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 297 | LT-CHEV-VOLT | Chevrolet Volt | 2011-2011 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 298 | LT-CHRY-300 | Chrysler 300 | 2001-2001 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 299 | LT-CHRY-LEBARON | Chrysler LeBaron | 1994-1994 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 300 | LT-CHRY-PACIFICA | Chrysler Pacifica | 2008-2008 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 301 | LT-DODG-INTREPID | Dodge Intrepid | 2002-2002 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 302 | LT-FORD-ASPIRE | Ford Aspire | 1996-1996 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 303 | LT-FORD-BRONCOII | Ford Bronco II | 1987-1987 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 304 | LT-FORD-CMAX | Ford C-max | 2013-2013 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 305 | LT-FORD-CROWNVICTORI | Ford Crown Victoria | 1988-1988 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 306 | LT-FORD-FESTIVA | Ford Festiva | 1993-1993 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 307 | LT-FORD-GALAXIE | Ford GALAXIE | 1970-1970 | classic |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 308 | LT-FORD-MUSTANG | Ford Mustang | 1993-1993 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 309 | LT-FORD-TAURUS | Ford Taurus | 1995-1995 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 310 | LT-FORD-THUNDERBIRD | Ford Thunderbird | 1994-1994 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 311 | LT-FORD-TRANSIT | Ford Transit | 2016-2016 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 312 | LT-FORD-ZX2 | Ford ZX2 | 2002-2002 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 313 | LT-GMC-CUTAWAYVAN | Gmc Cutaway Van | 1990-1990 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 314 | LT-HOND-ACCORD | Honda Accord | 1988-1988 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 315 | LT-HOND-FIT | Honda Fit | 2016-2016 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 316 | LT-HYUN-ELANTRA | Hyundai Elantra | 2017-2017 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 317 | LT-HYUN-SANTAFE | Hyundai Santa Fe | 2019-2019 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 318 | LT-HYUN-SONATA | Hyundai Sonata | 2003-2003 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 319 | LT-HYUN-VELOSTER | Hyundai Veloster | 2013-2013 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 320 | LT-INFI-G20 | Infiniti G20 | 2002-2002 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 321 | LT-INFI-M35 | Infiniti M35 | 2006-2006 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 322 | LT-INFI-Q50 | Infiniti Q50 | 2015-2015 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 323 | LT-JEEP-GRANDWAGONEE | Jeep Grand Wagoneer | 1987-1987 | classic |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 324 | LT-KIA-AMANTI | Kia Amanti | 2004-2004 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 325 | LT-KIA-RIO | Kia Rio | 2004-2004 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 326 | LT-KIA-RONDO | Kia Rondo | 2007-2007 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 327 | LT-KIA-SEPHIA | Kia Sephia | 1998-1998 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 328 | LT-KIA-SPECTRA | Kia Spectra | 2003-2003 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 329 | LT-KIA-SPORTAGE | Kia Sportage | 1999-1999 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 330 | LT-LAND-DISCOVERY | Land Rover Discovery | 2004-2004 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 331 | LT-LAND-LR2 | Land Rover LR2 | 2013-2013 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 332 | LT-LAND-RANGEROVEREV | Land Rover Range Rover Evoque | 2016-2016 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 333 | LT-LAND-RANGEROVERSP | Land Rover Range Rover Sport | 2012-2012 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 334 | LT-LEXU-GS | Lexus GS | 2004-2004 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 335 | LT-MAZD-BSERIES | Mazda B-Series | 1986-1986 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 336 | LT-MAZD-MAZDA6 | Mazda Mazda6 | 2015-2015 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 337 | LT-MERC-190 | Mercedes-Benz 190 | 1965-1965 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 338 | LT-MERC-300 | Mercedes-Benz 300 | 1985-1985 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 339 | LT-MERC-CCLASS | Mercedes-Benz C-Class | 1998-1998 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 340 | LT-MERC-GLCLASS | Mercedes-Benz GL-Class | 2008-2008 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 341 | LT-MERC-MONTEREY | Mercury Monterey | 1965-1965 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 342 | LT-MITS-DIAMANTE | Mitsubishi Diamante | 2001-2001 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 343 | LT-MITS-FORKLIFT | Mitsubishi FORKLIFT | 2021-2021 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 344 | LT-MITS-LANCERSPORTB | Mitsubishi Lancer SportBack | 2004-2004 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 345 | LT-MITS-MIRAGEG4 | Mitsubishi Mirage G4 | 2017-2017 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 346 | LT-MITS-OUTLANDER | Mitsubishi Outlander | 2004-2004 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 347 | LT-MITS-OUTLANDERSPO | Mitsubishi Outlander Sport | 2018-2018 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 348 | LT-NISS-JUKE | Nissan Juke | 2011-2011 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 349 | LT-NISS-NV | Nissan NV | 2015-2015 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 350 | LT-PONT-FIREBIRD | Pontiac Firebird | 1987-1987 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 351 | LT-PONT-GRANDAM | Pontiac Grand AM | 1997-1997 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 352 | LT-PONT-GRANDPRIX | Pontiac Grand Prix | 1989-1989 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 353 | LT-PONT-MONTANASV6 | Pontiac Montana/ SV6 | 2003-2003 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 354 | LT-PONT-TRANSSPORT | Pontiac Trans Sport | 1994-1994 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 355 | LT-SATU-L200 | Saturn L200 | 2003-2003 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 356 | LT-SATU-SL1 | Saturn SL1 | 2000-2000 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 357 | LT-SATU-SW2 | Saturn SW2 | 1999-1999 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 358 | LT-TESL-MODELS | Tesla Model S | 2015-2015 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 359 | LT-TOYO-SUPRA | Toyota Supra | 1992-1992 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 360 | LT-VOLK-CC | Volkswagen CC | 2012-2012 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 361 | LT-VOLK-EOS | Volkswagen Eos | 2009-2009 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 362 | LT-VOLK-JETTA | Volkswagen Jetta | 1994-1994 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 363 | LT-VOLK-RABBIT | Volkswagen Rabbit | 1981-1981 | classic |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 364 | LT-VOLV-164E | Volvo 164E | 1972-1972 | classic |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 365 | LT-VOLV-C70 | Volvo C70 | 2007-2007 | long-tail |  | 1 | 1/0/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 366 | LT-VOLV-CABOVERENGIN | Volvo Cab Over Engine LT | 2020-2020 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 367 | LT-VOLV-S40 | Volvo S40 | 2004-2004 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 368 | LT-VOLV-S60 | Volvo S60 | 2013-2013 | long-tail |  | 1 | 0/0/1 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
| 369 | LT-VOLV-XC60 | Volvo XC60 | 2013-2013 | long-tail |  | 1 | 0/1/0 | NOT RESEARCHED | 0/0 |  |  | 14.4 |
