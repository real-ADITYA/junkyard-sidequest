# Report I — API Usage & Research Limitations

## Credentials and access discovered (2026-12-07)
| API | Access | Quota | Used for |
|---|---|---|---|
| eBay Browse `item_summary/search` (app token, client-credentials) | ✅ | 5,000/day (`buy.browse`) | Active listings, prices, fitment-filtered counts |
| eBay Browse `getItem` | ✅ | shares 5,000/day | `estimatedSoldQuantity` (lifetime, multi-qty listings only), return terms |
| eBay Browse `getItems` (bulk) | ❌ 403 Insufficient permissions | — | — |
| eBay Marketplace Insights (sold history) | ❌ not in keyset's rate-limit list | — | Would provide sold data; needs eBay approval |
| eBay `sell.research.product_insight` | listed (5,000/day) but needs a **user** token + likely limited-release approval; not tested | — | Possible Terapeak-equivalent |
| CompsAPI (sold listings) | ⛔ **blocked by network**: TLS to compsapi.com is intercepted by a Fortinet firewall (cert issuer "Fortinet … FG6H1ETB21903761"). Not bypassed. | 100/month | 0 calls used, full allowance remains |
| seodata.dev keyword volume | ✅ | 50/day, 500/month | 46 lookups (`data/search_volume.csv`) |
| RedditAPIs | ✅ key present | $0.50 credit | **0 calls used** (reserved; low value vs. cost) |

## Calls consumed
- eBay Browse live calls: **5194** (~104% of one day's 5,000). Plus 12198 cache hits at zero cost.
- seodata: 46 keyword lookups (30 remaining today; ~480 this month).
- CompsAPI: 0 / 100. RedditAPIs: 0.
- Every call is logged in `data/api_request_log.csv` (no secrets). Raw responses are cached in `data/cache/` and reused automatically.

## Coverage
- First pass: 99 hand-picked generations × 28 predetermined component types = **357 generation-component candidates** plus 14 cross-make searches. 371 evaluated, 76k+ active listings analyzed, 678 listings probed for lifetime sold quantity. Those 99 generations held only 818 of 2,274 yard vehicles (36.0%).
- 2,300 Chesterfield vehicles scraped (all 3 yards).
- Expanded research (Report J): every yard vehicle mapped to a generation or long-tail bucket; market-led discovery ran for every defined generation, and every planned candidate is either tested or screened out. `python3 scripts/discover.py --plan` lists every request and whether the cache already answers it (`data/research_queue.csv`).
- Fitment noise: eBay's compatibility filter returns many listings for other vehicles (sellers attach broad fitment tables). `scripts/relevance.py` drops titles that name only a different model or only out-of-range years. Some noise remains where a title names no model.

## Inaccessible / missing data
- **30/60/90-day sold units, sold prices, true sell-through:** missing for every item.
- Accepted best-offer prices: not available (and shouldn't be treated as sold prices anyway).
- Exact OEM catalog fitment: part numbers are mined from seller titles and are **unverified**.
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

## How to get the missing sold data (prioritized)
1. **eBay Seller Hub → Research → Product Research (Terapeak)**, free for sellers. For each row in `reports/terapeak_search_list.csv`: Sold tab, Last 90 days (also 1 year), Condition = Used, Category = eBay Motors > Parts & Accessories. Record *Total sold*, *Avg sold price*, *Sell-through* and *Total sellers* in `data/manual_sold_observations.csv` (template created).
2. **CompsAPI** from a network that doesn't intercept TLS (for example, home internet): `python3 scripts/compsapi_run.py --dry-run` first to see the 60 planned queries, then confirm the endpoint path in their docs (the client has a placeholder path), then `python3 scripts/compsapi_run.py --budget 60`. That keeps 40 of the 100 monthly calls in reserve.
3. **Re-score:** `python3 scripts/analyze.py && python3 scripts/match_yard.py && python3 scripts/build_reports.py`. Items with ≥5 sales/month, a realistic net of $20 or more, and a sold-to-active ratio of 1.0 or higher are promoted to BUY.

## Recommended future API refreshes
- Weekly: Chesterfield scrape (free) plus re-match.
- Monthly: re-run `validate.py` with `refresh=True` for the top 60 cids only (~120 Browse calls).
- Next research batch: run the queue in `data/research_queue.csv` (Report J) in priority order: discovery (A1/A2), shared-platform parts (B), then validation (C).

## Security note
API keys were pasted into chat and are stored only in `.env` (chmod 600, git-ignored). They aren't in logs, caches or reports. Rotate the CompsAPI `sk_live` key and the eBay cert ID if this chat is shared.
