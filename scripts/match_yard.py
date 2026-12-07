"""Match live Chesterfield inventory to scored opportunities. 0 API calls. Re-run after scrape_chesterfield.py."""
import csv, collections, datetime, re, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import candidates as C
import taxonomy as T

# gen_id -> list of (yard MAKE, yard model names)
GEN_MATCH = {
 "TOY-CAMRY-XV40": [("TOYOTA", ["Camry"])], "TOY-CAMRY-XV50": [("TOYOTA", ["Camry"])], "TOY-COROLLA-E140": [("TOYOTA", ["Corolla"])],
 "TOY-RAV4-XA30": [("TOYOTA", ["RAV4"])], "TOY-RAV4-XA40": [("TOYOTA", ["RAV4"])], "TOY-HIGHLANDER-XU40": [("TOYOTA", ["Highlander"])],
 "TOY-SIENNA-XL20": [("TOYOTA", ["Sienna"])], "TOY-SIENNA-XL30": [("TOYOTA", ["Sienna"])], "TOY-TACOMA-N200": [("TOYOTA", ["Tacoma"])],
 "TOY-TUNDRA-XK50": [("TOYOTA", ["Tundra"])], "TOY-4RUNNER-N210": [("TOYOTA", ["4-Runner", "4Runner"])], "TOY-PRIUS-XW20": [("TOYOTA", ["PRIUS"])],
 "TOY-PRIUS-XW30": [("TOYOTA", ["PRIUS"])], "LEX-RX-XU30": [("LEXUS", ["RX"])], "LEX-ES-XV40": [("LEXUS", ["ES"])], "LEX-GX470": [("LEXUS", ["GX"])],
 "HON-ACCORD-7": [("HONDA", ["Accord"])], "HON-ACCORD-8": [("HONDA", ["Accord"])], "HON-CIVIC-8": [("HONDA", ["Civic"])], "HON-CIVIC-7": [("HONDA", ["Civic"])],
 "HON-CRV-2": [("HONDA", ["CR-V"])], "HON-CRV-3": [("HONDA", ["CR-V"])], "HON-CRV-4": [("HONDA", ["CR-V"])], "HON-ODYSSEY-3": [("HONDA", ["Odyssey"])],
 "HON-ODYSSEY-4": [("HONDA", ["Odyssey"])], "HON-PILOT-1": [("HONDA", ["Pilot"])], "HON-PILOT-2": [("HONDA", ["Pilot"])], "HON-ELEMENT": [("HONDA", ["Element"])],
 "ACU-TL-3": [("ACURA", ["TL"])], "ACU-MDX-2": [("ACURA", ["MDX"])],
 "NIS-ALTIMA-4": [("NISSAN", ["Altima"])], "NIS-ALTIMA-5": [("NISSAN", ["Altima"])], "NIS-ROGUE-1": [("NISSAN", ["Rogue"])],
 "NIS-FRONTIER-D40": [("NISSAN", ["Frontier", "Xterra"])], "NIS-PATHFINDER-R51": [("NISSAN", ["Pathfinder"])], "NIS-MURANO-Z50": [("NISSAN", ["Murano"])],
 "INF-G35-V35": [("INFINITI", ["G35"])], "INF-G37-V36": [("INFINITI", ["G37", "G25"])],
 "SUB-OUTBACK-4": [("SUBARU", ["Outback", "Legacy"])], "SUB-FORESTER-3": [("SUBARU", ["Forester"])], "SUB-IMPREZA-3": [("SUBARU", ["Impreza"])],
 "MAZ-3-BK": [("MAZDA", ["Mazda3", "3I"])], "MAZ-MX5-NC": [("MAZDA", ["MX-5", "Miata"])], "MAZ-MX5-NB": [("MAZDA", ["MX-5", "Miata"])],
 "FOR-F150-11": [("FORD", ["F-150"])], "FOR-F150-12": [("FORD", ["F-150"])], "FOR-F150-13": [("FORD", ["F-150"])],
 "FOR-SD-1": [("FORD", ["F-250", "F-350"])], "FOR-SD-2": [("FORD", ["F-250", "F-350"])],
 "FOR-EXPLORER-3": [("FORD", ["Explorer"]), ("MERCURY", ["Mountaineer"])], "FOR-EXPLORER-5": [("FORD", ["Explorer"])],
 "FOR-ESCAPE-2": [("FORD", ["Escape"]), ("MERCURY", ["Mariner"])], "FOR-ESCAPE-3": [("FORD", ["Escape"])],
 "FOR-FUSION-1": [("FORD", ["Fusion"]), ("MERCURY", ["Milan"])], "FOR-MUSTANG-S197": [("FORD", ["Mustang"])], "FOR-RANGER-3": [("FORD", ["Ranger"])],
 "FOR-EXPEDITION-2": [("FORD", ["Expedition"])], "FOR-EDGE-1": [("FORD", ["Edge"])],
 "GM-GMT800": [("CHEVROLET", ["Silverado", "Avalanche"]), ("GMC", ["Sierra"])], "GM-GMT900": [("CHEVROLET", ["Silverado", "Avalanche"]), ("GMC", ["Sierra"])],
 "GM-K2XX": [("CHEVROLET", ["Silverado"]), ("GMC", ["Sierra"])],
 "GM-GMT800-SUV": [("CHEVROLET", ["Tahoe", "Suburban"]), ("GMC", ["Yukon", "Yukon XL", "Suburban"]), ("CADILLAC", ["Escalade"])],
 "GM-GMT900-SUV": [("CHEVROLET", ["Tahoe", "Suburban"]), ("GMC", ["Yukon", "Yukon XL"]), ("CADILLAC", ["Escalade"])],
 "GM-GMT360": [("CHEVROLET", ["Trailblazer"]), ("GMC", ["Envoy"])], "GM-IMPALA-9": [("CHEVROLET", ["Impala", "Impala Limited"])],
 "GM-MALIBU-7": [("CHEVROLET", ["Malibu"])], "GM-EQUINOX-2": [("CHEVROLET", ["Equinox"]), ("GMC", ["Terrain"])],
 "GM-LAMBDA": [("CHEVROLET", ["Traverse"]), ("GMC", ["Acadia"]), ("BUICK", ["Enclave"]), ("SATURN", ["Outlook"])],
 "GM-COLORADO-1": [("CHEVROLET", ["Colorado"]), ("GMC", ["Canyon"])], "GM-CAMARO-5": [("CHEVROLET", ["Camaro"])],
 "RAM-DR": [("DODGE", ["Ram"])], "RAM-DS": [("DODGE", ["Ram"]), ("RAM", ["1500", "Ram"])],
 "JEEP-WJ": [("JEEP", ["Grand Cherokee"])], "JEEP-WK": [("JEEP", ["Grand Cherokee"])], "JEEP-WK2": [("JEEP", ["Grand Cherokee"])],
 "JEEP-JK": [("JEEP", ["Wrangler"])], "JEEP-TJ": [("JEEP", ["Wrangler"])], "JEEP-KJ": [("JEEP", ["Liberty"])],
 "DOD-RT": [("DODGE", ["Grand Caravan", "Grand Caravan."]), ("CHRYSLER", ["Town and Country"]), ("VOLKSWAGEN", ["Routan"])],
 "CHR-LX": [("CHRYSLER", ["300", "300C"]), ("DODGE", ["Charger", "Magnum"])], "DOD-CHALLENGER-3": [("DODGE", ["Challenger"])],
 "DOD-DURANGO-2": [("DODGE", ["Durango", "Dakota"]), ("CHRYSLER", ["Aspen"])], "JEEP-MK": [("JEEP", ["Patriot", "Compass"])],
 "HYU-SONATA-6": [("HYUNDAI", ["Sonata"])], "HYU-ELANTRA-5": [("HYUNDAI", ["Elantra"])], "HYU-SANTAFE-2": [("HYUNDAI", ["Santa Fe"])],
 "KIA-SOUL-1": [("KIA", ["Soul"])], "KIA-OPTIMA-3": [("KIA", ["Optima"])],
 "VW-MK4": [("VOLKSWAGEN", ["Jetta", "Golf", "GTI", "Jetta Wagon"])], "VW-MK5": [("VOLKSWAGEN", ["Jetta", "Golf", "GTI", "Rabbit", "Jetta SportWagen"])],
 "VW-BEETLE-1": [("VOLKSWAGEN", ["Beetle"])], "AUD-A4-B67": [("AUDI", ["A4"])],
 "BMW-E46": [("BMW", ["323i", "323iC", "325i", "325xi", "325Ci", "330i", "330xi", "330Ci"])], "BMW-E90": [("BMW", ["328i", "328xi", "335i", "325i", "330i", "330xi"])],
 "BMW-E53": [("BMW", ["X5"])], "MB-W163": [("MERCEDES-BENZ", ["M-Class"])], "MB-W164": [("MERCEDES-BENZ", ["M-Class"])],
 "MB-W203": [("MERCEDES-BENZ", ["C-Class"])], "VOL-XC90-1": [("VOLVO", ["XC90"])],
}
# MK4 vs MK5 Jetta/Golf and E46 vs E90 split by year (handled by gen years). Beetle 1998-2010 only.

def years(s):
    a, b = s.split("-"); return int(a), int(b)

def main():
    inv = list(csv.DictReader(open("data/junkyard_inventory.csv")))
    sc = list(csv.DictReader(open("data/opportunity_scores.csv")))
    by_gen = collections.defaultdict(list)
    for r in sc:
        if r["classification"] in ("CONDITIONAL BUY", "RESEARCH REQUIRED") and r["net_real"] not in ("", "None") and float(r["net_real"]) >= 15:
            by_gen[r["gen_id"]].append(r)
    retrieved = inv[0]["retrieved"] if inv else ""
    today = datetime.date(2026, 12, 7)
    out, veh = [], []
    for v in inv:
        y = int(v["year"]) if v["year"].isdigit() else 0
        # One generation per vehicle (most specific, scripts/taxonomy.py). GEN_MATCH above is kept only as the
        # record of how the first research pass matched vehicles (used by coverage_audit.py).
        for gid in [T.gen_id(v)]:
            opps = sorted(by_gen.get(gid, []), key=lambda r: -float(r["net_real"]))
            if not opps: continue
            sd = datetime.datetime.strptime(v["set_date"], "%m/%d/%Y").date()
            age = (today - sd).days
            # Survival heuristic (assumption): interior parts on popular vehicles are picked over within weeks.
            surv = 0.85 if age <= 7 else 0.65 if age <= 21 else 0.45 if age <= 60 else 0.25
            buy = [o for o in opps if o["classification"] == "CONDITIONAL BUY"]
            tot = sum(float(o["net_real"]) for o in buy)
            mins = sum(int(o["removal_min"]) for o in buy)
            veh.append(dict(store=v["store"], row=v["row"], year=y, make=v["make"], model=v["model"], color=v["color"], vin=v["vin"], set_date=v["set_date"], days_in_yard=age,
                            gen_id=gid, n_targets=len(buy), research_targets=len(opps) - len(buy), total_net_real=round(tot, 2), expected_net_after_survival=round(tot * surv, 2),
                            removal_minutes=mins, net_per_removal_hr=round(tot / (mins / 60), 2) if mins else 0, survival_assumption=surv,
                            targets="; ".join(f'{o["component_name"]} (sell ~${o["exp_sale_real"]}, net ~${o["net_real"]}, max pay ${o["max_acq_price"]}, yard ${o["yard_price"]})' for o in buy),
                            research_items="; ".join(o["component_name"] for o in opps if o["classification"] != "CONDITIONAL BUY"),
                            inventory_retrieved=retrieved, photo_lookup=f"https://chesterfieldauto.com/search-our-inventory-by-location (search {v['make']} {v['model']}; VIN {v['vin']})"))
            for o in opps:
                out.append(dict(store=v["store"], row=v["row"], vin=v["vin"], year=y, make=v["make"], model=v["model"], color=v["color"], set_date=v["set_date"], days_in_yard=age,
                                cid=o["cid"], component=o["component_name"], classification=o["classification"], yard_price=o["yard_price"], max_acq=o["max_acq_price"],
                                exp_sale=o["exp_sale_real"], net=o["net_real"], tools=o["tools"], test=o["test"], confidence=o["confidence"]))
    veh.sort(key=lambda r: (-r["expected_net_after_survival"], -r["net_per_removal_hr"]))
    for i, r in enumerate(veh, 1): r["priority"] = i
    with open("data/yard_shopping_list_by_vehicle.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["priority"] + [k for k in veh[0] if k != "priority"]); w.writeheader(); w.writerows(veh)
    with open("data/yard_shopping_list_by_part.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    print("matched vehicles", len(veh), "part lines", len(out))
    for r in veh[:25]:
        print(r["priority"], r["store"], r["row"], r["year"], r["make"], r["model"], r["color"], r["set_date"], r["n_targets"], r["total_net_real"], r["expected_net_after_survival"])

if __name__ == "__main__":
    main()
