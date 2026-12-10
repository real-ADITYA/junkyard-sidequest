# Junkyard → eBay Parts Finder

Finds used car parts in a local junkyard that are worth reselling on eBay.

A personal project I built while learning **agentic programming** in my first job as a Software Engineer I at CarMax. It's not CarMax work.

## How it works

```mermaid
flowchart LR
    A[Scrape yard inventory<br/>2,274 cars] --> B[Match each car<br/>to its parts]
    B --> C[Price parts on eBay<br/>asking + sold prices]
    C --> D[Estimate profit<br/>after fees and shipping]
    D --> E[Reports +<br/>phone field guide]
```

## Result

- It worked as software: 26 parts were backed by real sales data.
- It didn't work as a business, so I stopped.

**Why it didn't work as a business:**

- **Real prices were lower.** Sold prices ran about 20% below asking prices, and 13 of 38 "profitable" parts lost money on real sales data.
- **Fees and shipping eat the margin.** eBay takes about 14%, and labels cost $11–52. Bulky parts like headlights barely broke even.
- **Too few good parts.** Only 26 of 1,410 candidates passed.
- **Small profit for the time.** About $40 per part, before hours of pulling, cleaning, listing and shipping.
- **Unreliable supply.** Cars get crushed and parts get pulled before you arrive.

## How I built it with AI agents

```mermaid
flowchart LR
    P[Prompt<br/>drafted with OpenAI] --> Plan[Plan mode<br/>agree on steps]
    Plan --> Build[Build mode<br/>Claude writes code]
    Build --> Check[Verify<br/>run, test, review]
    Check --> Commit[Commit<br/>to git]
    Commit --> Plan
```

- **Stay in scope:** rules in [`CLAUDE.md`](CLAUDE.md) keep the agent on track (no paid API overspend, no secrets in logs).
- **Plan, then build:** big changes start as a plan I approve.
- **Verify:** the agent runs its code and [tests](tests/test_money.py); I review the diff.
- **Version control:** small commits make every change easy to check or undo.

## What my coursework added

| Course | Used here for |
|---|---|
| CMSC 320 Data Science | The whole data pipeline |
| STAT 400 Probability & Statistics | Medians, percentiles, price bias |
| CMSC 131/132 OOP | Modular scripts and tests |
| CMSC 330 Programming Languages | Regex filters and parsing |
| CMSC 335 Web Development | The field guide web page |
| CMSC 434 Human-Computer Interaction | A simple, phone-first design |
| CMSC 414 + INST 388 Security | Keeping API keys and data safe |
| CMSC 421 Artificial Intelligence | Working with AI agents |

## Run it

```bash
sh scripts/refresh.sh                  # scrape the yard and rebuild everything
python3 -m unittest discover tests     # run the tests
```

Needs Python 3 only. API keys go in a git-ignored `.env` file; everything can rebuild from the cache without them.
