"""Cached, logged API client. Secrets are read from .env and never written to logs/cache.
Every network call appends a row to data/api_request_log.csv; responses are cached in data/cache/<api>/<sha>.json
and reused forever unless refresh=True."""
import os, json, hashlib, time, csv, datetime, base64, urllib.request, urllib.parse, urllib.error, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = {}
# .env is optional at import time so cache-only scripts (coverage audit, discover --plan) run without secrets.
# A network fetch without the needed key fails loudly (KeyError on ENV[...]); cached responses never need it.
if os.path.exists(os.path.join(ROOT, ".env")):
    for line in open(os.path.join(ROOT, ".env")):
        if "=" in line and not line.startswith("#"):
            k, v = line.strip().split("=", 1); ENV[k] = v
LOG = os.path.join(ROOT, "data", "api_request_log.csv")
LIVE = {"browse_search": 0}  # live (non-cached) Browse search calls made by this process
CACHE = os.path.join(ROOT, "data", "cache")

def _log(api, endpoint, params, status, cached, note=""):
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["timestamp", "api", "endpoint", "params", "http_status", "from_cache", "note"])
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), api, endpoint, json.dumps(params, sort_keys=True), status, cached, note])

def _cached(api, key, fetch, refresh=False):
    d = os.path.join(CACHE, api); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, hashlib.sha1(key.encode()).hexdigest()[:16] + ".json")
    if os.path.exists(p) and not refresh:
        return json.load(open(p)), True, p
    data = fetch()
    with open(p + ".tmp", "w") as fh: json.dump({"_key": key, "_retrieved": datetime.datetime.now().isoformat(timespec="seconds"), "data": data}, fh)
    os.replace(p + ".tmp", p)   # all or nothing: an interrupted save never leaves a broken cache file
    return {"_key": key, "data": data}, False, p

def _http(url, headers=None, data=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try: body = json.loads(body)
        except Exception: pass
        return e.code, {"error": body}

# ---------------- eBay ----------------
_TOK = {"t": None, "exp": 0}
def ebay_token():
    if _TOK["t"] and time.time() < _TOK["exp"] - 60: return _TOK["t"]
    auth = base64.b64encode(f"{ENV['EBAY_APP_ID']}:{ENV['EBAY_CERT_ID']}".encode()).decode()
    st, d = _http("https://api.ebay.com/identity/v1/oauth2/token",
                  {"Authorization": "Basic " + auth, "Content-Type": "application/x-www-form-urlencoded"},
                  b"grant_type=client_credentials&scope=https%3A%2F%2Fapi.ebay.com%2Foauth%2Fapi_scope")
    _log("ebay", "oauth2/token", {}, st, False, "app token")
    _TOK["t"] = d["access_token"]; _TOK["exp"] = time.time() + d.get("expires_in", 7200)
    return _TOK["t"]

def ebay_search(q, category_ids="6030", condition="USED", limit=200, extra_filter="", refresh=False, sort=None, compat=None, fieldgroups=None, offset=0, cache_only=False):
    """Browse item_summary/search. condition USED|NEW|ANY. Returns raw response dict."""
    cond = {"USED": "conditionIds:{3000}", "NEW": "conditionIds:{1000|1500}", "ANY": ""}[condition]
    filt = ",".join(x for x in ["buyingOptions:{FIXED_PRICE|AUCTION|BEST_OFFER}", "itemLocationCountry:US", cond, extra_filter] if x)
    params = {"category_ids": category_ids, "limit": str(limit), "filter": filt}
    if q: params = {"q": q, **params}  # q first keeps cache keys of the original pass identical
    if sort: params["sort"] = sort
    if fieldgroups: params["fieldgroups"] = fieldgroups
    if offset: params["offset"] = str(offset)
    if compat: params["compatibility_filter"] = compat
    url = "https://api.ebay.com/buy/browse/v1/item_summary/search?" + urllib.parse.urlencode(params)
    def fetch():
        st, d = _http(url, {"Authorization": "Bearer " + ebay_token(), "X-EBAY-C-MARKETPLACE-ID": "EBAY_US",
                            "X-EBAY-C-ENDUSERCTX": "contextualLocation=country=US,zip=23224"})
        LIVE["browse_search"] += 1
        _log("ebay", "browse/item_summary/search", params, st, False)
        if st == 400 and "12503" in json.dumps(d): return {"total": 0, "itemSummaries": [], "note": "12503 no compatibility results"}
        if st != 200: raise RuntimeError(f"eBay {st}: {d}")
        return d
    if cache_only:
        p = os.path.join(CACHE, "ebay_browse", hashlib.sha1(url.encode()).hexdigest()[:16] + ".json")
        return json.load(open(p))["data"] if os.path.exists(p) else None
    r, hit, _ = _cached("ebay_browse", url, fetch, refresh)
    if hit: _log("ebay", "browse/item_summary/search", params, 200, True)
    return r["data"]

def ebay_get_items(item_ids, refresh=False):
    """Browse getItems (bulk, max 20). Returns estimatedAvailabilities incl. estimatedSoldQuantity."""
    ids = ",".join(item_ids[:20])
    url = "https://api.ebay.com/buy/browse/v1/item/?item_ids=" + urllib.parse.quote(ids)
    def fetch():
        st, d = _http(url, {"Authorization": "Bearer " + ebay_token(), "X-EBAY-C-MARKETPLACE-ID": "EBAY_US"})
        _log("ebay", "browse/getItems", {"n": len(item_ids[:20])}, st, False)
        if st != 200: raise RuntimeError(f"eBay {st}: {d}")
        return d
    r, hit, _ = _cached("ebay_items", url, fetch, refresh)
    if hit: _log("ebay", "browse/getItems", {"n": len(item_ids[:20])}, 200, True)
    return r["data"]

def summarize(resp, must=(), exclude=()):
    """Price stats over item summaries whose title contains all `must` tokens and none of `exclude`.
    Prices are ASKING prices (item + shipping where given), not sold prices."""
    items = resp.get("itemSummaries", []) or []
    keep = []
    for it in items:
        t = it.get("title", "").lower()
        if any(m.lower() not in t for m in must): continue
        if any(x.lower() in t for x in exclude): continue
        try: p = float(it["price"]["value"])
        except Exception: continue
        ship = None
        for so in it.get("shippingOptions", []) or []:
            c = so.get("shippingCost", {}).get("value")
            if c is not None: ship = float(c); break
        keep.append({"id": it.get("itemId"), "legacy": it.get("legacyItemId"), "title": it.get("title"), "price": p, "ship": ship,
                     "seller": (it.get("seller") or {}).get("username"), "fb": (it.get("seller") or {}).get("feedbackScore"),
                     "cond": it.get("condition"), "url": it.get("itemWebUrl"), "created": it.get("itemCreationDate")})
    prices = sorted(k["price"] for k in keep)
    q = lambda f: prices[min(len(prices) - 1, int(f * len(prices)))] if prices else None
    return {"total_matches_api": resp.get("total", 0), "sampled": len(items), "kept": len(keep),
            "p25": q(.25), "median": statistics.median(prices) if prices else None, "p75": q(.75),
            "min": prices[0] if prices else None, "max": prices[-1] if prices else None,
            "free_ship_share": round(sum(1 for k in keep if k["ship"] == 0) / len(keep), 2) if keep else None,
            "sellers": len({k["seller"] for k in keep}), "items": keep}

# ---------------- seodata ----------------
def seo_volume(q, refresh=False):
    url = "https://api.seodata.dev/v1/keyword?" + urllib.parse.urlencode({"q": q, "country": "us"})
    def fetch():
        st, d = _http(url, {"Authorization": "Bearer " + ENV["SEODATA_KEY"], "User-Agent": "parts-research/1.0"})
        _log("seodata", "v1/keyword", {"q": q}, st, False)
        if st == 404: return {"keyword": q, "volume": 0, "note": "404 no data"}
        if st != 200: raise RuntimeError(f"seodata {st}: {d}")
        return d
    r, hit, _ = _cached("seodata", url, fetch, refresh)
    if hit: _log("seodata", "v1/keyword", {"q": q}, 200, True)
    return r["data"]

def seo_account():
    st, d = _http("https://api.seodata.dev/v1/account", {"Authorization": "Bearer " + ENV["SEODATA_KEY"], "User-Agent": "parts-research/1.0"})
    _log("seodata", "v1/account", {}, st, False, "free")
    return d

# ---------------- RedditAPIs ----------------
def reddit_search(q, subreddit=None, limit=100, refresh=False):
    p = {"q": q, "limit": str(limit)}
    if subreddit: p["subreddit"] = subreddit
    url = "https://api.redditapis.com/api/reddit/search?" + urllib.parse.urlencode(p)
    def fetch():
        st, d = _http(url, {"Authorization": "Bearer " + ENV["REDDITAPIS_KEY"], "User-Agent": "parts-research/1.0"})
        _log("redditapis", "api/reddit/search", p, st, False, "$0.0015")
        if st != 200: raise RuntimeError(f"reddit {st}: {d}")
        return d
    r, hit, _ = _cached("reddit", url, fetch, refresh)
    if hit: _log("redditapis", "api/reddit/search", p, 200, True)
    return r["data"]

# ---------------- CompsAPI (sold data) ----------------
# Spec: CompsAPI OpenAPI 1.4.0 (servers: https://api.compsapi.com). Auth: X-API-Key header. The marketing site compsapi.com
# is TLS-intercepted on the research network, but the API host is not. /v1/usage and /v1/health do not count against limits.
COMPS = "https://api.compsapi.com"
def _comps_h(): return {"X-API-Key": ENV["COMPSAPI_KEY"], "Accept": "application/json", "User-Agent": "parts-research/1.0"}
def comps_usage():
    st, d = _http(COMPS + "/v1/usage", _comps_h())
    _log("compsapi", "v1/usage", {}, st, False, f"free: does not count; used={d.get('monthly_used')}" if st == 200 else "free: does not count")
    return st, d
def comps_search(q, refresh=False, **kw):
    """GET /v1/sold. One request = one call against the plan. Cached forever by full URL (key never in the URL)."""
    p = {"q": q, **kw}
    url = COMPS + "/v1/sold?" + urllib.parse.urlencode(p)
    def fetch():
        st, d = _http(url, _comps_h())
        _log("compsapi", "v1/sold", p, st, False, "counts toward plan")
        if st != 200: raise RuntimeError(f"compsapi {st}: {d}")
        return d
    r, hit, _ = _cached("compsapi", url, fetch, refresh)
    if hit: _log("compsapi", "v1/sold", p, 200, True)
    return r["data"]
