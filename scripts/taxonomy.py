"""One place that assigns a yard vehicle to a generation (used by coverage_audit, match_yard, build_datasets, discover)."""
import re, generations_all as GA

def _parse(spec):
    return [(mk, [m.strip() for m in mods.split(",")]) for mk, mods in (p.split(":", 1) for p in spec.split("|"))]

GENS = [dict(g, _yard=_parse(g["yard"])) for g in GA.GENS]
BY_ID = {g["gid"]: g for g in GENS}

def year(v):
    return int(v["year"]) if str(v["year"]).isdigit() else 0

def assign(v):
    """Most specific defined generation (shortest year span) containing this make/model/year, else None."""
    y = year(v)
    hits = [g for g in GENS if g["y0"] <= y <= g["y1"] and any(v["make"] == mk and v["model"] in mods for mk, mods in g["_yard"])]
    return min(hits, key=lambda g: (g["y1"] - g["y0"], GENS.index(g))) if hits else None

def gen_id(v):
    g = assign(v)
    if g: return g["gid"]
    mk = re.sub(r"[^A-Z0-9]", "", v["make"].upper())[:4]; md = re.sub(r"[^A-Za-z0-9]", "", v["model"]).upper()[:12]
    return f"LT-{mk}-{md}"
