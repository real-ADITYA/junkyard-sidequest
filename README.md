# Junkyard → eBay Parts Intelligence

A data pipeline that tries to answer one question: **which used car parts in a local self-service junkyard are actually worth pulling and reselling on eBay?**

It scrapes the yard's live inventory (2,274 vehicles), maps every car to a vehicle generation, prices 1,410 candidate parts against eBay asking prices (165,863 listings) and real sold prices (10,397 sold listings), and turns the results into reports and a phone-friendly field guide for walking the yard.

I built it as a personal project while learning **agentic programming** in my first role as a Software Engineer I at CarMax. It is not CarMax work and uses no CarMax data or systems. This README is also a showcase of what I learned in my University of Maryland coursework.

## Outcome

The pipeline worked. It produced a sold-data-backed shortlist of 26 parts and a $100 first-trip plan. The side business didn't: it never turned into reliable profit, so I've stopped. I'm keeping the repo public because the engineering, and the way it was built, are the parts worth showing.

Some of the most useful findings were negative ones. Real sold prices ran about **20% below asking prices**, and **13 of 38** parts that looked profitable on asking prices failed once checked against actual sales. Headlights, the obvious "big ticket" item, mostly lost money or barely broke even once oversize shipping was priced in.

## How it was built: agentic programming

Most of the code was written by AI agents that I directed, reviewed and corrected. These are the practices I took away.

- **Plan first, then build.** I used an orchestrator workflow that switches between a *plan* mode (read the code, propose the approach, list the steps) and a *build* mode (make the change, run it, verify it). Larger changes such as the sold-data phase, the trip plan and the repo audit started as plans I approved before any code changed.
- **The right model for each job.** I used OpenAI models to draft and refine prompts and requirements. I used Claude (Claude Code) to generate, run and debug the code programmatically.
- **Stay in scope.** The agent's rules live in [`CLAUDE.md`](CLAUDE.md), so every session starts with the same constraints:
  - Nothing is labeled BUY without real sales evidence passing a fixed rule.
  - Paid API calls keep a 5-call reserve, and the agent checks the free quota endpoint before spending any.
  - Secrets stay in `.env` and are never written to logs, cache keys or reports.
  - My real purchase ledger is never overwritten.

  When I said "do not spend the remaining API calls yet", that became a hard limit, not a suggestion.
- **Version control as the safety net.** Work landed in reviewable commits, one per phase. I could diff what the agent changed, roll back, and use cleanup commits to strip things down ("massive simplification / cleanup").
- **Verify, don't trust.** The agent had to run what it wrote:
  - rebuild the pipeline from cache
  - syntax-check the generated JavaScript
  - open the field guide in a browser and screenshot it
  - simulate a sale to check the ledger math

  A full repo audit found 9 issues, including two that could lose data or overspend the API quota. They were fixed with [unit tests](tests/test_money.py) that would fail if the money math broke.
- **Persistent memory, kept short.** Decisions that had to outlive one session were saved as short notes, such as "no BUY without sales evidence" and how the API quota really works. Details the code already records stayed out.
- **The human decides.** The agent proposed and I chose: which data to buy, when to stop expanding and focus on evidence quality, when to simplify the UI, and when to stop the project.

## Engineering practices in this repo

- **Cache everything, log everything.** Every API response is cached on disk and reused, and every call is logged without secrets. The whole pipeline rebuilds from cache with **zero** API calls.
- **Polite scraping.** The scraper only reads public, robots.txt-allowed pages, at about 1 request per 1.2 seconds. It also never tried to bypass a corporate TLS-inspecting firewall; it found the API host that worked through it.
- **Conservative economics.** Profit is modeled from the 25th-percentile sold price and the worst-case yard price. It counts eBay fees, dimensional-weight shipping, packaging, a returns reserve and overhead. All assumptions are in one place ([`data/assumptions.json`](data/assumptions.json)).
- **Safe writes.** Cache files and the ledger are written to a temp file and swapped in atomically, so a crash can't leave them half-written. A failed scrape stops the refresh instead of silently reusing old inventory.
- **Feedback loop.** [`scripts/ledger.py`](scripts/ledger.py) turns my own purchases and sales into realized profit, days to sell and return rate. It also demotes parts that lose money or don't sell.
- **Safe output.** The field guide escapes every scraped or eBay-supplied string before rendering it.

## Coursework → this project

My University of Maryland coursework, with what each course taught and where it shows up here.

| Course | What I learned | Where it shows up here |
|---|---|---|
| CMSC 131 / 132: Object-Oriented Programming I & II | Java, program design, testing, data structures, APIs | Modular pipeline stages with clear inputs and outputs; unit tests |
| CMSC 216: Introduction to Computer Systems | C, assembly, memory, UNIX | Shell pipeline (`refresh.sh`), exit codes, atomic file replacement |
| CMSC 250: Discrete Structures | Logic, sets, counting, proofs | Exact rule logic for BUY/PASS verdicts and title filters |
| CMSC 330: Organization of Programming Languages | Paradigms, regular expressions, parsing (OCaml) | Regex-based title relevance filters, year parsing and HTML parsing |
| CMSC 351: Algorithms | Algorithm design and complexity | Greedy value-of-evidence ranking to spend a 100-call API budget where it matters most |
| CMSC 320: Introduction to Data Science | End-to-end data pipeline: acquire, clean, analyze, communicate | The whole project: scrape → clean → model → reports and field guide |
| STAT 400: Applied Probability and Statistics I | Distributions, sampling, estimation | Medians and percentiles, sold-vs-ask bias, window scaling when a sample page is full |
| INST 123: Databases for All | Relational modeling, keys, queries | CSV tables joined on one key (`cid` = generation + part) |
| CMSC 335: Web Application Development with JavaScript | Front-end JavaScript, data-driven interfaces | Single-file field guide with search, tabs, filters and saved state |
| CMSC 434: Introduction to Human-Computer Interaction | User-centered design, iteration, usability | Phone-first field guide, simplified after real use (fewer tabs, a static search bar) |
| CMSC 414: Computer and Network Security | Threats, authentication, web security | Secrets kept out of code, logs and git history; output escaping |
| INST 388K / 388M / 388N: Pen Testing, Ethical Hacking, Blue Teaming | Recon, web testing, defensive analysis | Respecting robots.txt, rate limits and the firewall instead of bypassing them |
| CMSC 421: Introduction to Artificial Intelligence | Search, planning, agents | Working with AI coding agents: planning, tool use, verification |
| CMSC 416: Introduction to Parallel Computing | OpenMP, MPI, CUDA, performance measurement | — |
| CMSC 430: Introduction to Compilers | Interpreters and compilers (OCaml → x86) | — |
| CMSC 389E: Digital Logic Design Through Minecraft | Gates, ALU, CPU datapath | — |
| MATH 141, MATH 240 / 461 | Calculus II; linear algebra (MATLAB) | — |

## Repository guide

**Quick start** (Python 3, standard library only):

```bash
sh scripts/refresh.sh                  # scrape the yard, then rebuild everything from cache
python3 -m unittest discover tests     # money-math and safety tests
```

API keys, needed only for new network calls, go in a git-ignored `.env` file. Cached data is enough to rebuild every output.

**Pipeline** (each step reads the previous step's files in `data/`):

1. `scrape_chesterfield.py`: yard inventory.
2. `coverage_audit.py`, `discover.py`, `validate.py`: map every vehicle to a generation, then discover and price candidate parts (eBay Browse API).
3. `analyze.py`: economics, scores and classification.
4. `compsapi_run.py`, `sold_part_numbers.py`, `evidence.py`: sold-price evidence, part numbers, and the BUY rule.
5. `ledger.py`, `trip_plan.py`: your own results, and a budgeted trip plan.
6. `build_datasets.py`, `build_reports.py`, `build_field_guide.py`: CSV datasets, Markdown reports and the HTML field guide.

**Reports** (in [`reports/`](reports/)):

- A, vehicle market intelligence
- B, top components
- C, undersupplied parts
- D, competitors
- E, live shopping list
- F, field guide
- G, business economics
- I, API usage and limitations
- J, coverage audit
- K, sales evidence
- the [first-trip plan](reports/first_trip_plan.md)

<details>
<summary><b>Datasets in <code>data/</code></b></summary>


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

</details>
