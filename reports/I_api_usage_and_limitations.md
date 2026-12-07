# Report I — API Usage & Research Limitations

## Credentials and access discovered (2026-12-07)
| API | Access | Quota | Used for |
|---|---|---|---|
| eBay Browse `item_summary/search` (app token, client-credentials) | ✅ | 5,000/day (`buy.browse`) | Active listings, prices, fitment-filtered counts |
| eBay Browse `getItem` | ✅ | shares 5,000/day | `estimatedSoldQuantity` (lifetime, multi-qty listings only), return terms |
| eBay Browse `getItems` (bulk) | ❌ 403 Insufficient permissions | — | — |
| eBay Marketplace Insights (sold history) | ❌ not in keyset's rate-limit list | — | Would provide sold data; needs eBay approval |
| eBay `sell.research.product_insight` | listed (5,000/day) but needs a **user** token + likely limited-release approval; not tested | — | Possible Terapeak-equivalent |
| CompsAPI `GET /v1/sold` (sold listings, newest first, ≤240 per call, ≤3 years) | ✅ via `api.compsapi.com` (the API host has a valid certificate; only the marketing site `compsapi.com` is intercepted by the Fortinet firewall, and that was not bypassed). Auth: `X-API-Key`. `/v1/usage` and `/v1/health` are free. | 100/month, 10/min | Sold prices and velocity (Report K) |
| seodata.dev keyword volume | ✅ | 50/day, 500/month | 46 lookups (`data/search_volume.csv`) |
| RedditAPIs | ✅ key present | $0.50 credit | **0 calls used** (reserved; low value vs. cost) |

## Calls consumed
- eBay Browse live calls: **5194** (~104% of one day's 5,000). Plus 12198 cache hits at zero cost.
- seodata: 46 keyword lookups (30 remaining today; ~480 this month).
- CompsAPI: 57 of 100 were already used this month before this project made any call (per `/v1/usage`; not in our log). This project used **38** (`/v1/sold`, logged), leaving **5 in reserve**. RedditAPIs: 0.
- Every call is logged in `data/api_request_log.csv` (no secrets). Raw responses are cached in `data/cache/` and reused automatically.

## Coverage
- First pass: 99 hand-picked generations × 28 predetermined component types = **357 generation-component candidates** plus 14 cross-make searches. 371 evaluated, 76k+ active listings analyzed, 678 listings probed for lifetime sold quantity. Those 99 generations held only 818 of 2,274 yard vehicles (36.0%).
- 2,300 Chesterfield vehicles scraped (all 3 yards).
- Expanded research (Report J): every yard vehicle mapped to a generation or long-tail bucket; market-led discovery ran for every defined generation, and every planned candidate is either tested or screened out. `python3 scripts/discover.py --plan` lists every request and whether the cache already answers it (`data/research_queue.csv`).
- Fitment noise: eBay's compatibility filter returns many listings for other vehicles (sellers attach broad fitment tables). `scripts/relevance.py` drops titles that name only a different model or only out-of-range years. Some noise remains where a title names no model.

## Inaccessible / missing data
- **Sold prices and velocity:** available for 49 candidates (Report K). The other ~1,360 still rest on asking prices. A full CompsAPI page holds the newest 240 sales, so for busy searches the window is shorter than 90 days; velocity is scaled to the span actually covered.
- **Units vs listings:** a multi-quantity listing's `units_sold` can be its lifetime total, so velocity counts sold *listings* (a floor); units are kept as a ceiling.
- Accepted best-offer prices: not available (and shouldn't be treated as sold prices anyway).
- Exact OEM catalog fitment: part numbers are mined from seller titles. For the shortlist they come from **sold** titles (`data/sold_part_numbers.csv`); four were checked against dealer/GM catalogs (`data/oem_verification.csv`). Most remain seller-consistent but catalog-unverified.
- Return reasons, seasonal patterns: not measured.

## Assumptions (see `data/assumptions.json`)
- **aftermarket_cap_note**: If a new aftermarket substitute has >=50 lifetime units sold (Browse getItem estimatedSoldQuantity), realistic used OEM price is capped at max(1.5x that price, used p25).
- **fvf_rate**: 0.136
- **fvf_note**: eBay US final value fee assumed 13.6% of total (item + shipping + sales tax). Verify current Parts & Accessories rate in Seller Hub.
- **per_order_fee**: 0.4
- **buyer_sales_tax**: 0.06
- **yard_sales_tax**: 0.06
- **overhead_per_part**: 2.5
- **overhead_note**: $1 admission + ~25 mi round trip @ $0.70/mi ~ $18.50 per visit, spread over ~8 parts
- **process_minutes**: 20
- **process_note**: clean 5 + photo 5 + list 5 + pack/ship 5 min per unit (excludes removal)
- **walk_minutes**: 5
- **sold_discount**: 0.85
- **sold_note**: Realistic sale price = 85% of median ACTIVE asking price (sold data unavailable on this network). Conservative = min(p25, 70% of median). Optimistic = median.
- **return_reserve**: {'low': 0.03, 'low-med': 0.05, 'med': 0.08, 'med-high': 0.12, 'high': 0.18}
- **ship_free**: True
- **ship_note**: Free shipping modeled (most competitors offer it). Label cost from USPS Ground Advantage commercial, avg zone ~5, Dec 2026 estimates; dimensional weight applied above 1 cu ft (divisor 166).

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
