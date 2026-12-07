"""Title-relevance filter for fitment-filtered eBay listings.

Sellers often attach broad compatibility tables, so an EXACT fitment match can still be a part for a different
vehicle (e.g. a Mazda 3 brake light returned for a CX-9). A listing is kept when its title names this generation's
model, or names no known model at all; it is dropped when it names only other models, or when every year it
states falls outside the generation (+/- 1 year)."""
import re, taxonomy as T

STOP = {"grand", "town", "range", "land", "new", "park", "monte", "santa", "model", "crown", "super", "town & country", "rav", "e"}

def _pat(name):
    toks = [t for t in re.split(r"[\s\-/]+|(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", name.lower()) if t]
    return r"(?<![a-z0-9])" + r"[\s\-]?".join(re.escape(t) for t in toks) + r"(?![a-z0-9])" if toks else None

def _aliases(g):
    names = set()
    for _, mods in g["_yard"]:
        for m in mods:
            names.add(m)
            w = re.split(r"[\s\-/]+", m)[0]
            if len(w) >= 4 and w.lower() not in STOP: names.add(w)
    names.add(g["model"].split("/")[0])
    return {p for p in (_pat(n) for n in names) if p}

ALIAS = {g["gid"]: _aliases(g) for g in T.GENS}
# Common US models, so a listing for a model Chesterfield doesn't stock is still recognised as "another model".
EXTRA = ("RDX ILX TLX RLX ZDX TSX RSX Integra Legend Outlander Lancer Galant Endeavor Montero Mirage Eclipse Cross Rogue Murano Maxima Sentra Altima "
         "Versa Juke Frontier Titan Armada Xterra Pathfinder Quest Cube Leaf Camry Corolla Avalon Venza Sienna Highlander 4Runner Tacoma Tundra Sequoia "
         "RAV4 Prius Matrix Yaris Accord Civic Pilot Odyssey Ridgeline Element Fit Insight HR-V CR-V Passport Explorer Expedition Excursion Escape Edge Flex "
         "Fusion Focus Fiesta Taurus Mustang Ranger Bronco Transit Malibu Impala Cruze Equinox Traverse Tahoe Suburban Silverado Colorado Trailblazer Blazer "
         "Camaro Corvette Sonic Spark Volt Acadia Terrain Yukon Sierra Canyon Envoy Enclave Encore Regal LaCrosse Lucerne Escalade SRX CTS ATS XTS DTS "
         "Charger Challenger Durango Journey Caliber Avenger Dart Magnum Nitro Caravan Wrangler Liberty Compass Patriot Renegade Commander Cherokee "
         "Sonata Elantra Accent Tucson Santa Fe Veracruz Azera Genesis Optima Sorento Sportage Soul Forte Rio Sedona Outback Forester Legacy Impreza "
         "Crosstrek Tribute CX-5 CX-7 CX-9 Mazda3 Mazda6 MX-5 Jetta Passat Golf Beetle Tiguan Touareg Atlas RX330 RX350 ES350 GS350 IS250 GX470 LS430 "
         "MKZ MKX MKS Navigator Aviator Mountaineer Milan Sable Outlook Vue Aura Ion G6 Vibe Torrent").split()
ALL = sorted({p for s in ALIAS.values() for p in s} | {_pat(n) for n in EXTRA})
RX = {gid: re.compile("|".join(sorted(s, key=len, reverse=True))) for gid, s in ALIAS.items()}
RX_ALL = re.compile("|".join(sorted(ALL, key=len, reverse=True)))
YR4 = re.compile(r"(?<!\d)(19[5-9]\d|20[0-3]\d)(?!\d)")
YR2 = re.compile(r"(?<![\d$.])(\d{2})\s?-\s?(\d{2})(?![\d.])")

def years_in(title):
    ys = {int(y) for y in YR4.findall(title)}
    for a, b in YR2.findall(title):
        for x in (a, b):
            v = int(x); ys.add(2000 + v if v <= 35 else 1900 + v)
    return ys

def relevant(gid, title):
    g = T.BY_ID.get(gid)
    if not g: return True
    t = title.lower()
    if not RX[gid].search(t) and RX_ALL.search(t): return False
    ys = years_in(title)
    if ys and all(y < g["y0"] - 1 or y > g["y1"] + 1 for y in ys): return False
    return True
