# Junkyard → eBay Small OEM Parts Intelligence (Chesterfield Auto Parts)

Research date **2026-12-07**. Everything here is reproducible from `scripts/` and the local cache, with no extra API calls.

> **Coverage status:** the first research pass covered 99 hand-picked generations (36% of yard vehicles) with a fixed list of 28 component types. The expansion maps every yard vehicle to a generation (Report J) and queues market-led discovery plus vehicle-specific candidates. Those queued requests need the eBay keys in `.env`, which this checkout doesn't have. Until they run, treat truck/SUV conclusions as provisional.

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
| I. API usage, limitations, how to get sold data | [reports/I_api_usage_and_limitations.md](reports/I_api_usage_and_limitations.md) · [reports/terapeak_search_list.csv](reports/terapeak_search_list.csv) |
| J. Research coverage audit (every yard generation, status, request plan) | [reports/J_coverage_audit.md](reports/J_coverage_audit.md) |

## Report H: datasets (`data/`)
| File | Rows | Contents |
|---|---|---|
| `active_listings_items.csv` | 76619 | Item-level evidence behind every observation (deduped by itemId). |
| `active_market_observations.csv` | 371 | One row per candidate: used/new active counts, price quartiles, seller counts, listing age (eBay Browse, asking prices). |
| `api_request_log.csv` | 3278 | Every API call: time, endpoint, params, status, cache hit. No secrets. |
| `assumptions.json` | - | Every modeling assumption (fees, shipping, sold discount, overhead). |
| `chesterfield_price_list.csv` | 542 | Fixed menu prices + core charges. |
| `competitors.csv` | 284 | Seller-level aggregates (Report D). |
| `components.csv` | 52 | Component specs: tools, removal time, tests, programming, package size (28 first-pass + 24 vehicle-specific types). |
| `coverage_matrix.csv` | 369 | Every generation / long-tail bucket in the yard: quantity per store, first-pass status, tested/planned components, failure-pattern notes, priority score. |
| `coverage_by_vehicle.csv` | 2274 | Every yard vehicle with its generation and whether the first pass covered it. |
| `coverage_segment_bias.csv` | - | Like-for-like component results by segment (selection-bias test). |
| `coverage_summary.json` | - | Headline coverage numbers. |
| `research_queue.csv` | - | Every planned eBay request (discovery, shared-platform, validation) in priority order, with cache status. |
| `discovered_market.csv` / `discovered_categories.csv` / `discovered_components.json` | - | Written by `discover.py --mine` after discovery runs: part types the market lists per generation. |
| `interchangeability.csv` | 958 | Part numbers seen across multiple generations (title co-occurrence; verify in OEM catalog). |
| `junkyard_inventory.csv` | 2274 | Chesterfield vehicles (store, row, VIN, set date, photo link expires ~24h). Retrieved timestamp per row. |
| `junkyard_inventory.json` | - |  |
| `manual_sold_observations.csv` | 0 | EMPTY TEMPLATE: record Terapeak/CompsAPI sold data here. |
| `oem_part_numbers.csv` | 271 | Top part-number tokens per candidate mined from titles (UNVERIFIED). |
| `oem_part_numbers_from_listings.csv` | 2329 | All mined part-number tokens with frequency. |
| `opportunity_scores.csv` | 371 | Economics (cons/real/opt), max acquisition, break-even, score components, confidence, classification. |
| `search_volume.csv` | 45 | US monthly Google search volume for 45 part keywords (seodata). |
| `sold_quantity_probe.csv` | 678 | Lifetime estimatedSoldQuantity for 678 best-match listings (only transaction evidence available). |
| `source_references.csv` | 10 | Sources with URLs and retrieval dates. |
| `vehicles_generations.csv` | 273 | Generation table with yard counts, research status and opportunity rating (Report A). |
| `yard_shopping_list_by_part.csv` | 437 | One line per vehicle × target part. |
| `yard_shopping_list_by_vehicle.csv` | 320 | Donor vehicles ranked (Report E). |

Join key: `cid` = `GEN_ID|component` (for example `TOY-TACOMA-N200|jack_kit`). First-pass generations live in `scripts/candidates.py`; the full yard taxonomy (yard aliases, segment, platform, installed-base tier, failure-pattern hypotheses, shared-part groups) lives in `scripts/generations_all.py`, and new component specs in `scripts/components_ext.py`. `scripts/taxonomy.py` assigns each yard vehicle to one generation.

## Pipeline
1. `scripts/scrape_chesterfield.py`: yard inventory (polite, robots.txt-allowed public search pages).
2. `scripts/coverage_audit.py`: every yard vehicle → generation → research status and priority (0 calls).
3. `scripts/discover.py --plan` (0 calls) → `--run --max-calls N`: market-led discovery per generation (no keyword, fitment-filtered category scan) + shared-platform parts; `--mine` turns cached discovery into `discovered_components.json`.
4. `scripts/validate.py`: eBay Browse USED + NEW search per candidate with fitment filter, in priority order (cached; offline it uses only the cache and leaves the rest queued).
5. `scripts/sold_probe.py`: getItem lifetime sold quantities (cached).
6. `scripts/analyze.py`: economics, scores, classification. All assumptions are in `data/assumptions.json`.
7. `scripts/coverage_audit.py` → `match_yard.py` → `build_datasets.py` → `build_reports.py` → `build_field_guide.py`.
8. **Before every visit:** `sh scripts/refresh.sh` (only the yard scrape uses the network).
9. **To add sold data:** fill `data/manual_sold_observations.csv` from Terapeak, or run `scripts/compsapi_run.py` from a network that doesn't intercept TLS.

Secrets are in `.env` (chmod 600, git-ignored) and never written to logs, cache keys or reports.
