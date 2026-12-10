#!/bin/sh
# Weekly refresh before a yard visit. Only the scrape touches the network (Chesterfield, ~1 req/1.2s); everything else uses the cache.
cd "$(dirname "$0")/.." || exit 1
python3 scripts/scrape_chesterfield.py > data/cache/scrape_log.txt 2>&1 || { echo "yard scrape failed: inventory NOT refreshed (see data/cache/scrape_log.txt)"; exit 1; }
python3 scripts/analyze.py && python3 scripts/coverage_audit.py > /dev/null && python3 scripts/discover.py --plan > /dev/null && python3 scripts/match_yard.py && python3 scripts/compsapi_run.py --parse && python3 scripts/sold_part_numbers.py && python3 scripts/ledger.py > /dev/null && python3 scripts/evidence.py > /dev/null && python3 scripts/trip_plan.py > /dev/null && python3 scripts/build_datasets.py && python3 scripts/build_reports.py && python3 scripts/build_field_guide.py
