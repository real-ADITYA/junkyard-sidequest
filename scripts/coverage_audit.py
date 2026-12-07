"""Coverage audit: every Chesterfield vehicle -> generation -> research status. 0 API calls.
Writes:
  data/coverage_matrix.csv         one row per generation (or long-tail bucket) present in the yard
  data/coverage_by_vehicle.csv     one row per yard vehicle with its generation and research status
  data/coverage_segment_bias.csv   like-for-like component comparison across segments (legacy data)
  data/segment_comparison.csv      per-component truck/SUV vs car comparison on every tested candidate
  data/coverage_summary.json       headline numbers for reports
"""
import sys, os, csv, json, math, collections, statistics, re
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C
import generations_all as GA
import match_yard as MY
import taxonomy as T

TIER_W = {"A": 1.0, "B": 0.7, "C": 0.4, "D": 0.15}
FAIL_WORDS = ("fail", "break", "delaminat", "seiz", "recall", "pixel", "stepper", "goes black", "malfunction", "peel", "notorious", "known")

def load():
    inv = list(csv.DictReader(open("data/junkyard_inventory.csv")))
    obs = list(csv.DictReader(open("data/active_market_observations.csv")))
    sc = {r["cid"]: r for r in csv.DictReader(open("data/opportunity_scores.csv"))}
    return inv, obs, sc

def legacy_match(v):
    """Was this exact vehicle covered by the ORIGINAL research (same GEN_MATCH rules + years as match_yard.py)?"""
    y = int(v["year"]) if v["year"].isdigit() else 0
    out = []
    for gid, rules in MY.GEN_MATCH.items():
        a, b = MY.years(C.LEGACY_GENERATIONS[gid][2])
        if a <= y <= b and any(v["make"] == mk and v["model"] in mods for mk, mods in rules): out.append(gid)
    return out

def main():
    inv, obs, sc = load()
    gens = T.GENS
    tested_now = collections.defaultdict(set)
    for o in obs: tested_now[o["gen_id"]].add(o["component"])
    # pairs dropped because the discovery sample already showed a loss count as answered (not re-queried)
    if os.path.exists("data/screened_out_by_discovery.csv"):
        for o in csv.DictReader(open("data/screened_out_by_discovery.csv")): tested_now[o["gen_id"]].add(o["component"])
    legacy_tested = collections.defaultdict(list)
    for o in obs:
        if o["gen_id"] in C.LEGACY_GENERATIONS and o["component"] in C.LEGACY_GENERATIONS[o["gen_id"]][5]: legacy_tested[o["gen_id"]].append(o["component"])
    shared_gids = {gid for _, _, gl, _, _ in GA.SHARED for gid in gl}
    plat_count = collections.Counter(g["plat"] for g in gens)

    rows_v, by_gen = [], collections.defaultdict(list)
    for v in inv:
        g = T.assign(v); gid = T.gen_id(v)
        leg = legacy_match(v)
        by_gen[gid].append(v)
        rows_v.append(dict(store=v["store"], row=v["row"], year=v["year"], make=v["make"], model=v["model"], vin=v["vin"], set_date=v["set_date"],
                           gen_id=gid, defined_generation=bool(g), legacy_research_gen="; ".join(leg),
                           legacy_researched=bool(leg)))

    gmap = {g["gid"]: g for g in gens}
    matrix = []
    for gid, vs in by_gen.items():
        g = gmap.get(gid)
        years = sorted(int(v["year"]) for v in vs if v["year"].isdigit())
        st = collections.Counter(v["store"] for v in vs)
        leg_ids = sorted({x for v in vs for x in legacy_match(v)})
        tested = sorted({c for lid in leg_ids for c in legacy_tested.get(lid, [])})
        leg_rows = [r for lid in leg_ids for r in sc.values() if r["gen_id"] == lid]
        buys = [r for r in leg_rows if r["classification"] == "CONDITIONAL BUY"]
        best = max((float(r["net_real"]) for r in leg_rows if r["net_real"] not in ("", "None")), default=None)
        n_leg_v = sum(1 for v in vs if legacy_match(v))
        if n_leg_v == len(vs): status = "RESEARCHED"
        elif n_leg_v: status = "PARTIAL (some years outside researched range)"
        else: status = "NOT RESEARCHED"
        hyp = g["hyp"] if g else []
        new_c = [c for c in hyp if c not in tested]
        planned = list(C.GENERATIONS[gid][5]) if gid in C.GENERATIONS else []
        now = sorted(tested_now.get(gid, set()))
        if not g: status_now = "LONG TAIL: no generation defined (model with <3 yard units or outside defined years)"
        elif not now: status_now = f"QUEUED: 0/{len(planned)} components tested (needs API run)"
        elif len(now) < len(planned): status_now = f"PARTIAL: {len(now)}/{len(planned)} components answered (tested or screened out), {len(planned) - len(now)} queued"
        else: status_now = f"RESEARCHED: {len(now)}/{len(planned)} components answered (tested or screened out)"
        # ---- priority (the 5 criteria the audit asked for; no profitability prior) ----
        n = len(vs)
        p_avail = min(1, math.log1p(n) / math.log1p(60))
        p_base = TIER_W.get(g["tier"], 0.1) if g else 0.05
        p_fail = 1.0 if g and any(w in g["why"].lower() for w in FAIL_WORDS) else 0.4 if g else 0.0
        p_value = 0.5  # neutral for every gen: unresearched gens are not penalised (or boosted) by segment
        p_shared = 1.0 if gid in shared_gids else 0.6 if g and plat_count[g["plat"]] > 1 else 0.2 if g else 0.0
        pri = round(100 * (0.35 * p_avail + 0.20 * p_base + 0.15 * p_fail + 0.15 * p_value + 0.15 * p_shared), 1)
        matrix.append(dict(gen_id=gid, make=g["make"] if g else vs[0]["make"].title(), model=g["model"] if g else vs[0]["model"],
                           gen_years=f'{g["y0"]}-{g["y1"]}' if g else "", yard_years=f"{years[0]}-{years[-1]}" if years else "",
                           segment=g["seg"] if g else ("classic" if years and years[-1] < 1990 else "long-tail"),
                           platform=g["plat"] if g else "", us_base_tier_est=g["tier"] if g else "",
                           yard_total=n, richmond=st.get("Richmond", 0), southside=st.get("Southside", 0), fort_lee=st.get("Fort Lee", 0),
                           research_status_now=status_now, components_planned=len(planned), components_tested_now=len(now),
                           components_queued="; ".join(c for c in planned if c not in now),
                           first_pass_status=status, yard_vehicles_in_researched_years=n_leg_v, legacy_gen_ids="; ".join(leg_ids),
                           legacy_components_tested=len(tested), legacy_component_list="; ".join(tested), legacy_cond_buys=len(buys),
                           legacy_best_net_real=best, failure_pattern_notes=g["why"] if g else "",
                           hypothesis_components="; ".join(hyp), untested_hypotheses="; ".join(new_c),
                           shared_group=", ".join(s[0] for s in GA.SHARED if gid in s[2]),
                           p_availability=round(p_avail, 2), p_installed_base=p_base, p_failure=p_fail, p_shared=p_shared, priority_score=pri,
                           defined_generation=bool(g)))
    matrix.sort(key=lambda r: -r["priority_score"])
    for i, r in enumerate(matrix, 1): r["priority_rank"] = i
    keys = ["priority_rank"] + [k for k in matrix[0] if k != "priority_rank"]
    with open("data/coverage_matrix.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(matrix)
    with open("data/coverage_by_vehicle.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_v[0].keys())); w.writeheader(); w.writerows(rows_v)

    # ---------------- segment-bias test on the legacy data ----------------
    seg_of = {}
    for g in gens: seg_of.setdefault(g["gid"], g["seg"])
    srows = [r for r in sc.values() if r["gen_id"] in seg_of]
    comp_mix = collections.defaultdict(collections.Counter)
    for r in srows: comp_mix[seg_of[r["gen_id"]]][r["component"]] += 1
    bias = []
    for comp in sorted({r["component"] for r in srows}):
        for seg in sorted(comp_mix):
            rr = [r for r in srows if r["component"] == comp and seg_of[r["gen_id"]] == seg and r["net_real"] not in ("", "None")]
            if not rr: continue
            nets = [float(r["net_real"]) for r in rr]
            bias.append(dict(component=comp, segment=seg, n_gens_tested=len(rr), median_net_real=round(statistics.median(nets), 2),
                             share_cond_buy=round(sum(r["classification"] == "CONDITIONAL BUY" for r in rr) / len(rr), 2)))
    with open("data/coverage_segment_bias.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(bias[0].keys())); w.writeheader(); w.writerows(bias)

    truckish = {"truck-full", "truck-small", "suv"}
    def segclass(s): return "truck/SUV" if s in truckish else "car/CUV/van"
    truck_only = {c for c in C.COMPONENTS if all(segclass(seg_of[r["gen_id"]]) == "truck/SUV" for r in srows if r["component"] == c) and any(r["component"] == c for r in srows)}
    common = [c for c in {r["component"] for r in srows} if len({segclass(seg_of[r["gen_id"]]) for r in srows if r["component"] == c}) == 2]
    like = {}
    for cls in ("truck/SUV", "car/CUV/van"):
        rr = [r for r in srows if r["component"] in common and segclass(seg_of[r["gen_id"]]) == cls and r["net_real"] not in ("", "None")]
        allr = [r for r in srows if segclass(seg_of[r["gen_id"]]) == cls and r["net_real"] not in ("", "None")]
        like[cls] = dict(cands_all=len(allr), buy_rate_all=round(sum(r["classification"] == "CONDITIONAL BUY" for r in allr) / max(1, len(allr)), 3),
                         median_net_all=round(statistics.median(float(r["net_real"]) for r in allr), 2) if allr else None,
                         cands_common=len(rr), buy_rate_common=round(sum(r["classification"] == "CONDITIONAL BUY" for r in rr) / max(1, len(rr)), 3),
                         median_net_common=round(statistics.median(float(r["net_real"]) for r in rr), 2) if rr else None)

    # ---------------- segment verdict on ALL tested candidates (expanded research) ----------------
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    scored = [r for r in srows if r["net_real"] not in ("", "None")]
    for r in scored: by[r["component"]][segclass(seg_of[r["gen_id"]])].append(r)
    buy = lambda rr: sum(r["classification"] == "CONDITIONAL BUY" for r in rr) / len(rr)
    comp_cmp = []
    for c, d in sorted(by.items()):
        if len(d) < 2 or min(len(v) for v in d.values()) < 3: continue
        t, k = d["truck/SUV"], d["car/CUV/van"]
        comp_cmp.append(dict(component=c, truck_n=len(t), truck_buy_rate=round(buy(t), 2), truck_median_net=round(statistics.median(float(r["net_real"]) for r in t), 2),
                             car_n=len(k), car_buy_rate=round(buy(k), 2), car_median_net=round(statistics.median(float(r["net_real"]) for r in k), 2),
                             leader="truck/SUV" if buy(t) > buy(k) else "car/CUV/van" if buy(t) < buy(k) else "tie"))
    ok = {c["component"] for c in comp_cmp}
    tmix = collections.Counter(r["component"] for r in scored if segclass(seg_of[r["gen_id"]]) == "truck/SUV" and r["component"] in ok)
    car_at_truck_mix = sum(n * buy(by[c]["car/CUV/van"]) for c, n in tmix.items()) / max(1, sum(tmix.values()))
    trk = [r for r in scored if segclass(seg_of[r["gen_id"]]) == "truck/SUV" and r["component"] in ok]
    yard_of = {r["gen_id"]: r["yard_total"] for r in matrix}
    per_vehicle = {}
    for cls in ("truck/SUV", "car/CUV/van"):
        gs = {r["gen_id"] for r in scored if segclass(seg_of[r["gen_id"]]) == cls}
        bs = [r for r in scored if segclass(seg_of[r["gen_id"]]) == cls and r["classification"] == "CONDITIONAL BUY"]
        yv = sum(yard_of.get(g, 0) for g in gs)
        pool = sum(float(r["net_real"]) * yard_of.get(r["gen_id"], 0) for r in bs)
        per_vehicle[cls] = dict(generations=len(gs), yard_vehicles=yv, buy_candidates=len(bs), buys_per_generation=round(len(bs) / max(1, len(gs)), 2),
                                buy_net_per_yard_vehicle=round(pool / max(1, yv), 1), buy_net_pool=round(pool))
    verdict = dict(components_compared=len(comp_cmp), leader_counts=dict(collections.Counter(c["leader"] for c in comp_cmp)),
                   truck_buy_rate_like_for_like=round(sum(r["classification"] == "CONDITIONAL BUY" for r in trk) / max(1, len(trk)), 3),
                   car_buy_rate_at_truck_mix=round(car_at_truck_mix, 3), per_vehicle=per_vehicle)
    with open("data/segment_comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(comp_cmp[0].keys())); w.writeheader(); w.writerows(comp_cmp)

    # ---------------- summary ----------------
    nv = len(inv)
    mm = {(v["make"], v["model"]) for v in inv}
    norm = {(v["make"], v["model"].rstrip(".").strip().lower()) for v in inv}
    defined = [r for r in matrix if r["defined_generation"]]
    lt = [r for r in matrix if not r["defined_generation"]]
    leg_v = sum(1 for r in rows_v if r["legacy_researched"])
    legacy_in_yard = {x for r in rows_v for x in r["legacy_research_gen"].split("; ") if x}
    status_ct = collections.Counter(r["first_pass_status"] for r in matrix)
    status_v = collections.Counter()
    for r in matrix: status_v[r["first_pass_status"]] += r["yard_total"]
    now_v = collections.Counter()
    for r in matrix: now_v[r["research_status_now"].split(":")[0]] += r["yard_total"]
    make_rows = []
    for mk in sorted({v["make"] for v in inv}):
        vs = [r for r in rows_v if r["make"] == mk]
        make_rows.append(dict(make=mk, yard=len(vs), researched=sum(r["legacy_researched"] for r in vs),
                              pct=round(100 * sum(r["legacy_researched"] for r in vs) / len(vs))))
    make_rows.sort(key=lambda r: -r["yard"])
    summary = dict(vehicles=nv, makes=len({v["make"] for v in inv}), make_model_strings=len(mm), make_model_normalised=len(norm),
                   generations_present=len(matrix), defined_generations_present=len(defined), long_tail_buckets=len(lt),
                   long_tail_vehicles=sum(r["yard_total"] for r in lt),
                   legacy_generations_defined=len(C.LEGACY_GENERATIONS), legacy_generations_with_yard_vehicles=len(legacy_in_yard),
                   legacy_generations_without_yard_vehicles=len(C.LEGACY_GENERATIONS) - len(legacy_in_yard),
                   legacy_component_types=28, legacy_candidates=sum(1 for o in obs if o.get("origin") in ("legacy", "")), legacy_cross_make=len(C.CROSS),
                   vehicles_in_researched_generations=leg_v, pct_vehicles_researched=round(100 * leg_v / nv, 1),
                   first_pass_generations_by_status=dict(status_ct), first_pass_vehicles_by_status=dict(status_v), vehicles_by_status_now=dict(now_v),
                   candidates_planned=sum(len(g[5]) for g in C.GENERATIONS.values()), candidates_tested=len([o for o in obs if o['gen_id'] in C.GENERATIONS]), by_make=make_rows,
                   segment_like_for_like=like, segment_verdict=verdict, truck_only_components=sorted(truck_only), common_components=sorted(common),
                   expanded_component_types=len(C.COMPONENTS))
    json.dump(summary, open("data/coverage_summary.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "by_make"}, indent=1))
    for r in make_rows: print(r)

if __name__ == "__main__":
    main()
