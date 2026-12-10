# Junkyard Pull Guide

Finds used car parts in a local junkyard that are worth reselling on eBay.
A personal project I built while learning **agentic programming** in my first job as a Software Engineer I at CarMax. It's not CarMax work.

## What it looks like

Search a car to see which parts to pull, what to pay, and the expected profit.

![Field guide: searching "pilot" shows each part's yard price, sold price, profit, tools and what to inspect](docs/field-guide.jpg)

## Result

It worked as software: 26 parts were backed by real sales data, but didn't work as a business, so I stopped.

**Why?**

13 of 38 "profitable" parts actually **lost money** with fees when checking with real sales data.
**eBay** takes about 14%, and labels cost $11–52. Bulky parts like headlights barely broke even.
Only 26 of 1,410 candidates passed.
These popular parts are often damaged or taken within a day of arrival.

## How I built it with AI agents

```mermaid
flowchart LR
    P[Prompt<br/>drafted with OpenAI] --> Plan[Plan mode<br/>agree on steps]
    Plan --> Build[Build mode<br/>Claude writes code]
    Build --> Check[Verify<br/>run, test, review]
    Check --> Commit[Commit<br/>to git]
    Commit --> Plan
```

rules in [`CLAUDE.md`](CLAUDE.md) keep the agent on track (no paid API overspend, no secrets in logs).
openAI models construct my implementation plan
the agent runs its code and [tests](tests/test_money.py); I review the diff.
frequent commits to maintain version control

## What my coursework (University of Maryland) added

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
