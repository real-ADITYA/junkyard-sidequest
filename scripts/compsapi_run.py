"""Budgeted CompsAPI sold-data pull for the top candidates.
Run from a network that does NOT intercept TLS to compsapi.com. Confirm the endpoint path/params in
https://compsapi.com/docs and edit api.comps_search() before the first real run.
Usage: python3 scripts/compsapi_run.py --dry-run | --budget 60"""
import sys, os, csv, argparse, json
sys.path.insert(0, os.path.dirname(__file__))
import api
ap = argparse.ArgumentParser(); ap.add_argument("--budget", type=int, default=60); ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()
rows = list(csv.DictReader(open("reports/terapeak_search_list.csv")))[: a.budget]
used = sum(1 for r in csv.DictReader(open("data/api_request_log.csv")) if r["api"] == "compsapi" and r["from_cache"] == "False")
print(f"CompsAPI calls already used (logged): {used}/100. Planned: {len(rows)}. Reserve after run: {100-used-len(rows)}")
if 100 - used - len(rows) < 20: sys.exit("Refusing: would leave <20 calls in reserve.")
for r in rows:
    print(r["priority"], r["terapeak_keywords"])
    if a.dry_run: continue
    d = api.comps_search(r["terapeak_keywords"], condition="used", days="90")
    with open("data/compsapi_results.jsonl", "a") as f: f.write(json.dumps({"cid": r["cid"], "q": r["terapeak_keywords"], "resp": d}) + "\n")
