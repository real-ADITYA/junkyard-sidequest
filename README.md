# Junkyard → eBay Small OEM Parts Intelligence (Chesterfield Auto Parts)

Research date **2026-12-07**.

> **Evidence status:** sold data (CompsAPI, last 90 days) now covers 49 of 1,410 candidates. **26 parts are sold-verified BUYs with donors in the yard** ([Report K](reports/K_sales_evidence_and_shortlist.md), field guide *First trip* tab). Sold medians ran 20% under asking, and 13 of 38 asking-price CONDITIONAL BUYs failed on sold data. Everything else is still a hypothesis. Everything here is reproducible from `scripts/` and the local cache, with no extra API calls.

> **Coverage status:** the first pass covered 99 hand-picked generations (36% of yard vehicles) with a fixed list of 28 component types. The expansion maps every yard vehicle to a generation and tests 1396 candidates across 255 generations (market-discovered, failure-pattern and shared-platform parts), which covers 2136 of 2274 yard vehicles; the other 138 are long-tail one-offs. **Segment finding:** per vehicle, trucks/SUVs still carry about 2.2× the buy-grade net of a car. Like-for-like, though, the gap is small (28% vs 24% conditional-buy rate), and cars hold the larger total pool (Report J §4). All prices are active asks; sold data is still the main gap (Report I).

## Reports
| Report | File |
|---|---|
| A. Vehicle market intelligence | [reports/A_vehicle_market_intelligence.md](reports/A_vehicle_market_intelligence.md) |
| B. Top 100 components + separate rankings | [reports/B_top100_components.md](reports/B_top100_components.md) |
| C. Undersupplied opportunities | [reports/C_undersupplied_opportunities.md](reports/C_undersupplied_opportunities.md) |
| D. Competitor intelligence | [reports/D_competitor_intelligence.md](reports/D_competitor_intelligence.md) |
| E. Live shopping list (by yard and donor) | [reports/E_live_shopping_list.md](reports/E_live_shopping_list.md) |
| F. Mobile field guide | [reports/F_field_guide.html](reports/F_field_guide.html) (also published as a private claude.ai page) |
| G. Business economics and 30-day launch | [reports/G_business_economics.md](reports/G_business_economics.md) |
| H. Reusable database | this file + `data/` |
| I. API usage, limitations, how to get more sold data | [reports/I_api_usage_and_limitations.md](reports/I_api_usage_and_limitations.md) · [reports/terapeak_search_list.csv](reports/terapeak_search_list.csv) |
| J. Research coverage audit (every yard generation, status, request plan) | [reports/J_coverage_audit.md](reports/J_coverage_audit.md) |
| K. Sales evidence, market gaps, OEM checks, first-trip shortlist | [reports/K_sales_evidence_and_shortlist.md](reports/K_sales_evidence_and_shortlist.md) |

## Report H: datasets (`data/`)
| File | Rows | Contents |
|---|---|---|
| `active_listings_items.csv` | 165863 | Item-level evidence behind every observation (deduped by itemId). |
| `active_market_observations.csv` | 1410 | One row per candidate (first pass + expansion; `origin` = legacy / hypothesis / shared / discovered): used/new active counts, price quartiles, seller counts, listing age (eBay Browse asking prices, title-relevance filtered). |
| `api_request_log.csv` | 17507 | Every API call: time, endpoint, params, status, cache hit. No secrets. |
| `assumptions.json` | - | Every modeling assumption (fees, shipping, sold discount, overhead). |
| `chesterfield_price_list.csv` | 542 | Fixed menu prices + core charges. |
| `competitors.csv` | 676 | Seller-level aggregates (Report D). |
| `components.csv` | 55 | Component specs: tools, removal time, tests, programming, package size (28 first-pass + 27 vehicle-specific/module types). |
| `coverage_matrix.csv` | 369 | Every generation / long-tail bucket in the yard: quantity per store, first-pass status, tested/planned components, failure-pattern notes, priority score. |
| `coverage_by_vehicle.csv` | 2274 | Every yard vehicle with its generation, first-pass coverage and current research status. |
| `coverage_segment_bias.csv` | 263 | Like-for-like component results by segment (selection-bias test). |
| `coverage_summary.json` | - | Headline coverage numbers. |
| `research_queue.csv` | 4294 | Every planned eBay request (discovery, shared-platform, validation) in priority order, with cache status. |
| `discovered_market.csv` / `discovered_categories.csv` / `discovered_components.json` | 10841 / 20529 / - | Market-led discovery: part types the market lists per generation (no keyword), category counts, and the auto-queued components. |
| `screened_out_by_discovery.csv` | 247 | Discovered pairs not re-queried because the discovery sample already showed a loss. |
| `segment_comparison.csv` | 27 | Truck/SUV vs car/CUV/van buy rate and median net per component type, on every tested candidate. |
| `interchangeability.csv` | 2236 | Part numbers seen across multiple generations (title co-occurrence; verify in OEM catalog). |
| `junkyard_inventory.csv` | 2274 | Chesterfield vehicles (store, row, VIN, set date, photo link expires ~24h). Retrieved timestamp per row. |
| `junkyard_inventory.json` | - |  |
| `manual_sold_observations.csv` | 0 | Your Terapeak results (one row per search; never overwritten by the pipeline). |
| `compsapi_sold_items.csv` | 10397 | Every sold listing returned × candidate, with keep/drop reason and delivered price. |
| `compsapi_observations.csv` | 49 | Sold velocity and median per candidate (CompsAPI, 90 days; window scaled when a page is full). |
| `evidence_priority.csv` | 1410 | Every candidate: value-of-evidence score, sold metrics, transaction evidence, verdict (BUY / PASS (sold data) / NO SOLD DATA). |
| `evidence_summary.json` | - | Headline evidence numbers and the BUY rule. |
| `first_trip_shortlist.csv` | 26 | Sold-verified BUYs with donors in the yard (rows, years, colors), part numbers, variant notes. |
| `sold_part_numbers.csv` | 103 | Part numbers seen in ≥2 SOLD titles per candidate, with sold medians. |
| `oem_verification.csv` | 6 | Part numbers checked against dealer/GM catalog pages, with sources. |
| `compsapi_next_plan.csv` | 90 | Next sold searches ranked by value of evidence (for after the monthly reset). |
| `transaction_signals.csv` / `transaction_listings.csv` | 52 / 332 | Lifetime units sold on multi-quantity listings, by component and by listing (strict title checks). |
| `oem_part_numbers.csv` | 898 | Top part-number tokens per candidate mined from titles (UNVERIFIED). |
| `oem_part_numbers_from_listings.csv` | 5736 | All mined part-number tokens with frequency. |
| `opportunity_scores.csv` | 1410 | Economics (cons/real/opt), max acquisition, break-even, score components, confidence, classification. |
| `search_volume.csv` | 45 | US monthly Google search volume for 45 part keywords (seodata). |
| `sold_quantity_probe.csv` | 658 | Lifetime estimatedSoldQuantity for 658 best-match listings (only transaction evidence available; rebuild from cache with `sold_probe.py cached`). |
| `source_references.csv` | 10 | Sources with URLs and retrieval dates. |
| `vehicles_generations.csv` | 273 | Generation table with yard counts, research status and opportunity rating (Report A). |
| `yard_shopping_list_by_part.csv` | 3731 | One line per vehicle × target part. |
| `yard_shopping_list_by_vehicle.csv` | 1685 | Donor vehicles ranked (Report E). |

Join key: `cid` = `GEN_ID|component` (for example `TOY-TACOMA-N200|jack_kit`). First-pass generations live in `scripts/candidates.py`; the full yard taxonomy (yard aliases, segment, platform, installed-base tier, failure-pattern hypotheses, shared-part groups) lives in `scripts/generations_all.py`, and new component specs in `scripts/components_ext.py`. `scripts/taxonomy.py` assigns each yard vehicle to one generation.

## First trip and your own sales
- `reports/first_trip_plan.md`: the $100 Richmond plan (5 parts + 2 add-ons), with pull cards, max-pay prices, six rankings of the 26 sold-verified parts and audit flags. Built by `scripts/trip_plan.py`; per-part details are in `data/operational_audit.csv`.
- `data/my_ledger.csv`: log every purchase, listing, sale and return. `scripts/ledger.py` computes realized profit, days to sell and returns (`data/my_results_by_part.csv`, `data/my_calibration.json`). `evidence.py` then demotes parts you've lost money on and annotates the rest.

## Pipeline
1. `scripts/scrape_chesterfield.py`: yard inventory (polite, robots.txt-allowed public search pages).
2. `scripts/coverage_audit.py`: every yard vehicle → generation → research status and priority (0 calls).
3. `scripts/discover.py --plan` (0 calls) → `--run --max-calls N`: market-led discovery per generation (no keyword, fitment-filtered category scan) + shared-platform parts; `--mine` turns cached discovery into `discovered_components.json`.
4. `scripts/validate.py`: eBay Browse USED + NEW search per candidate with fitment filter, in priority order (cached; offline it uses only the cache and leaves the rest queued). `scripts/relevance.py` drops listings whose title names a different model or only out-of-range years (sellers' fitment tables are often too broad).
5. `scripts/sold_probe.py`: getItem lifetime sold quantities (cached).
6. `scripts/analyze.py`: economics, scores, classification. All assumptions are in `data/assumptions.json`.
7. `scripts/compsapi_run.py`: `--plan` (free quota check), `--run N` (sold searches, keeps a 5-call reserve), `--parse` (cache → observations). `sold_part_numbers.py` mines part numbers from sold titles. `evidence.py` ranks the value of evidence, applies the BUY rule and writes the shortlist and Terapeak list.
8. Rebuild order (CLAUDE.md): `analyze.py` → `coverage_audit.py` → `discover.py --plan` → `match_yard.py` → `compsapi_run.py --parse` → `sold_part_numbers.py` → `ledger.py` → `evidence.py` → `trip_plan.py` → `build_datasets.py` → `build_reports.py` → `build_field_guide.py`.
9. **Before every visit:** `sh scripts/refresh.sh` (only the yard scrape uses the network).
10. **To add sold data:** run the searches in `reports/terapeak_search_list.csv` and add rows to `data/manual_sold_observations.csv`, or use CompsAPI after the monthly reset.

Secrets are in `.env` (chmod 600, git-ignored) and never written to logs, cache keys or reports.
