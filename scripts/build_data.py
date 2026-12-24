#!/usr/bin/env python3
"""Build data.json (latest readings) and history.json (series for the retro-calibration).

Runs in the daily GitHub Action and locally (`python3 scripts/build_data.py`).
Every source below is keyless; BGEOMETRICS_TOKEN, when present, only lifts the
bitcoin-data.com rate limit (10 req/h anonymous) and may extend the history window.

Sources
  on-chain  bitcoin-data.com/v1/*          (BGeometrics)
            community-api.coinmetrics.io  (fallback for four series, see below)
  macro     fred.stlouisfed.org/graph/fredgraph.csv?id=*   (keyless CSV; no CORS,
            which is why it has to come through this Action rather than the page)
  ETF flow  farside.co.uk/bitcoin-etf-flow-all-data/  (HTML table, US$m; see
            MAINTENANCE.md — treated as best-effort, never fatal)

Nothing here is allowed to fail the build. A source that errors keeps its previous
value in data.json and is marked stale, because a report that silently drops a row
is worse than one that says "as of three days ago".
"""
import json, os, sys, time, csv, io, statistics, urllib.request, urllib.error, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ.get("BGEOMETRICS_TOKEN", "").strip()
UA = {"User-Agent": "btc-cycles/1.0 (+https://github.com/ronoel/btc-cycles)"}


def get(url, data=None, headers=None, tries=3):
    h = dict(UA)
    if headers:
        h.update(headers)
    body = json.dumps(data).encode() if data is not None else None
    if body:
        h["Content-Type"] = "application/json"
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=h)
            return urllib.request.urlopen(req, timeout=45).read()
        except Exception as e:  # noqa: BLE001 - any failure is non-fatal by design
            last = e
            time.sleep(2 + 3 * i)
    print(f"  ! {url} failed: {last}", file=sys.stderr)
    return None


# ---------------------------------------------------------------- on-chain
# Endpoint -> (key in the JSON rows, name we publish under).
# NOTE: `mvrv` and `mvrv-zscore` are DIFFERENT series. The ratio is market cap /
# realized cap (~1.24 today); the Z-score is that gap in standard deviations
# (~0.39 today). Until Aug 2026 this file fetched the ratio and published it as
# `mvrv_zscore`, so the report scored a Z-score threshold against a ratio. Both
# are published now, under honest names.
#
# Request budget: bitcoin-data.com allows 10 requests/hour anonymously and this list
# is now EIGHT of them, so retries are the thing that trips the limit, not the list.
# `fetch_onchain` therefore passes tries=2. If more series are ever added here, set
# BGEOMETRICS_TOKEN (the limit is the only thing it buys) rather than hoping.
#
# Added Aug 19, 2026: `sth-mvrv` plus `realized-price-sth`. The ratio carries 1,461
# days of daily history — the whole
# free window, which reaches back past the Nov 2022 bottom — so the short-term-holder
# row stopped being a hand-quoted research figure and joined the retro-calibration. The
# cost basis is fetched alongside it so the live row can be built as spot / cost basis,
# the same construction as the Realized Price row, instead of lagging on yesterday's
# published ratio. Note `sth-realized-price` and `/{last}` suffixes return empty bodies
# for several series on this API — `realized-price-sth` with no suffix is the one that
# works.
# Still deliberately NOT fetched, and why:
#   exchange-reserve-btc  HTTP 403, subscription only as of Aug 19, 2026.
#   hashribbons           free and returns {sma_30, sma_60, hashribbons:"Down"|...},
#                         but the classic signal is stateful ("cross AFTER capitulation")
#                         and a naive sma30>sma60 rule reads ACTIVE through any bull
#                         market. Validate the state field against Jan 2026 (the known
#                         misfire) and Nov 2022 before scoring on it.
ONCHAIN = [
    ("realized-price", "realizedPrice", "realized_price"),
    ("mvrv-zscore",    "mvrvZscore",    "mvrv_zscore"),
    ("mvrv",           "mvrv",          "mvrv"),
    ("nupl",           "nupl",          "nupl"),
    ("sopr",           "sopr",          "sopr"),
    ("puell-multiple", "puellMultiple", "puell"),
    ("sth-mvrv",       "sthMvrv",       "sth_mvrv"),
    ("realized-price-sth", "realizedPriceSth", "sth_realized_price"),
]


def fetch_onchain():
    latest, hist = {}, {}
    for path, field, name in ONCHAIN:
        url = f"https://bitcoin-data.com/v1/{path}"
        if TOKEN:
            url += f"?token={TOKEN}"
        raw = get(url, tries=2)
        if not raw:
            continue
        try:
            rows = json.loads(raw)
        except Exception:
            print(f"  ! {path}: unparseable response", file=sys.stderr)
            continue
        if not isinstance(rows, list) or not rows:
            print(f"  ! {path}: unexpected shape", file=sys.stderr)
            continue
        rows = [r for r in rows if r.get(field) is not None]
        rows.sort(key=lambda r: r["d"])
        latest[name] = {"d": rows[-1]["d"], "v": round(float(rows[-1][field]), 4)}
        hist[name] = {"d0": rows[0]["d"],
                      "v": [round(float(r[field]), 4) for r in rows]}
        print(f"  {name:15} {latest[name]['v']:>12}  ({latest[name]['d']}, {len(rows)}d)")
        time.sleep(1)  # be polite to the anonymous rate limit
    return latest, hist


# ------------------------------------------- on-chain fallback (CoinMetrics)
# Added Dec 7, 2026. bitcoin-data.com's free series ran ~7 days behind through the
# Dec 3-5 crash (Nov 30 on Dec 7), so the page scored NUPL and MVRV-Z at +0.11 / +0.22
# while spot sat ~10% under the Realized Price, where both are negative by definition.
# CoinMetrics community data lags one day and reproduces this provider's numbers:
# Realized Price, MVRV, NUPL to the 3rd decimal and MVRV-Z exactly when the Z-score
# uses the EXPANDING population standard deviation of market cap (checked Nov 20/29/30,
# 2026, Mar 13, 2024 and Nov 21, 2022; ANALYSIS-LOG.md Dec 7 and Nov 21). Same
# definitions, so this is a provider fallback, not a spec change. It only replaces a
# BGeometrics reading when it is NEWER, only for the series in CM_NAMES, and never writes
# history.json (the calibration stays on one provider). SOPR, Puell and the
# short-term-holder series have no community equivalent and stay on BGeometrics.
# `rcap30` (Dec 23, 2026) is not a fallback: the 30-day % change of realized cap exists only here.
CM_URL = ("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc"
          "&metrics=CapMrktCurUSD,CapMVRVCur,PriceUSD&frequency=1d&page_size=10000")
CM_NAMES = ("realized_price", "mvrv", "nupl", "mvrv_zscore", "rcap30")


def coinmetrics_latest(rows):
    """{name: {"d", "v", "src"}} for CM_NAMES from CoinMetrics daily rows, oldest first.

    The Z-score needs the whole market-cap history, so a short or broken page is
    rejected (returns {}) rather than published with a wrong denominator.
    """
    pts = []
    for r in rows:
        try:
            pts.append((r["time"][:10], float(r["CapMrktCurUSD"]),
                        float(r["CapMVRVCur"]), float(r["PriceUSD"])))
        except (KeyError, TypeError, ValueError):
            continue
    if len(pts) < 3650 or pts[0][0] > "2011-01-01":
        print(f"  ! coinmetrics: {len(pts)} rows from {pts[0][0] if pts else '-'}; "
              f"need the full history for the Z-score", file=sys.stderr)
        return {}
    d, mc, mvrv, px = pts[-1]
    sd = statistics.pstdev([p[1] for p in pts])
    vals = {"realized_price": px / mvrv, "mvrv": mvrv, "nupl": 1 - 1 / mvrv,
            "mvrv_zscore": (mc - mc / mvrv) / sd}
    # Realized cap (market cap / MVRV) against the reading dated exactly 30 days earlier; a gap
    # on that date leaves the key out rather than comparing against a different span.
    ago = (datetime.date.fromisoformat(d) - datetime.timedelta(days=30)).isoformat()
    base = next((m / r for dd, m, r, _ in reversed(pts) if dd == ago), None)
    if base:
        vals["rcap30"] = (mc / mvrv / base - 1) * 100
    return {k: {"d": d, "v": round(v, 4), "src": "coinmetrics"} for k, v in vals.items()}


def fetch_coinmetrics():
    rows, url, pages = [], CM_URL, 0
    while url and pages < 5:
        raw = get(url, tries=2)
        if not raw:
            return {}
        try:
            page = json.loads(raw)
        except Exception:
            print("  ! coinmetrics: unparseable response", file=sys.stderr)
            return {}
        rows += page.get("data") or []
        url, pages = page.get("next_page_url"), pages + 1
    out = coinmetrics_latest(rows)
    for k, v in out.items():
        print(f"  {k:15} {v['v']:>12}  ({v['d']}, coinmetrics)")
    return out


def overlay_newer(primary, fallback):
    """primary with each fallback reading swapped in where it is strictly newer (or
    the primary lacks it). Returns (merged, names_taken_from_fallback)."""
    out, used = dict(primary), []
    for name, cur in fallback.items():
        old = out.get(name)
        if not old or (cur.get("d") or "") > (old.get("d") or ""):
            out[name] = cur
            used.append(name)
    return out, used


# ------------------------------------------------------------------- macro
FRED = ["M2SL", "WALCL", "WTREGEN", "RRPONTSYD", "DFII10", "DGS10", "DGS2",
        "BAMLH0A0HYM2", "DTWEXBGS"]


def parse_fred_csv(raw, sid):
    """[(iso_date, value)] from a fredgraph.csv body, or [] if the body is not that CSV.

    Oct 21, 2026: FRED's maintenance page came back as HTTP 200 text/html, and its
    `<link ...Open+Sans:300,400,700>` line splits on commas into ("<link...:300", "400").
    The old parser took that as an observation, so every macro row published 400.0
    with an HTML fragment as its date -- and nothing was missing, so `stale` stayed
    clean. The header must name the series and every date must parse.
    """
    rows = list(csv.reader(io.StringIO(raw.decode(errors="replace"))))
    if not rows or len(rows[0]) < 2 or rows[0][1].strip() != sid:
        print(f"  ! {sid}: not a FRED CSV (starts {raw[:60]!r}); skipped", file=sys.stderr)
        return []
    pts = []
    for r in rows[1:]:
        if len(r) < 2 or r[1] in (".", ""):
            continue
        try:
            pts.append((datetime.date.fromisoformat(r[0]).isoformat(), float(r[1])))
        except ValueError:
            print(f"  ! {sid}: unparseable row {r[:2]!r}; series skipped", file=sys.stderr)
            return []
    return pts


def fetch_fred():
    out = {}
    for sid in FRED:
        raw = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}")
        if not raw:
            continue
        pts = parse_fred_csv(raw, sid)
        if pts:
            out[sid] = pts
            print(f"  {sid:14} {pts[-1][1]:>12}  ({pts[-1][0]}, {len(pts)} obs)")
    return out


def ma(pts, n):
    v = [p[1] for p in pts[-n:]]
    return sum(v) / len(v) if v else None


def build_macro(f):
    """Reduce the FRED series to the handful of readings the page actually scores.

    Deliberately small: DXY, real rates, the Fed balance sheet and M2 are one
    collinear liquidity factor, so they feed ONE composite row rather than four
    checklist rows. Credit spreads stay separate — they measure systemic stress,
    not liquidity, and the report uses them for drawdown DEPTH, not timing.
    """
    m = {}
    if "M2SL" in f:
        p = f["M2SL"]
        m["m2"] = {"d": p[-1][0], "level": p[-1][1],
                   "yoy": round((p[-1][1] / p[-13][1] - 1) * 100, 2) if len(p) > 13 else None,
                   "yoy_3m": round((p[-4][1] / p[-16][1] - 1) * 100, 2) if len(p) > 16 else None,
                   "yoy_6m": round((p[-7][1] / p[-19][1] - 1) * 100, 2) if len(p) > 19 else None}
    if all(k in f for k in ("WALCL", "WTREGEN", "RRPONTSYD")):
        tga, rrp = dict(f["WTREGEN"]), dict(f["RRPONTSYD"])
        # RRP is daily, TGA/WALCL weekly (Wednesday) — align on the WALCL dates.
        nl = []
        for d, v in f["WALCL"]:
            if d in tga and d in rrp:
                nl.append((d, round(v / 1000 - tga[d] / 1000 - rrp[d], 1)))
        if nl:
            m["netliq"] = {"d": nl[-1][0], "v": nl[-1][1],
                           "w4": nl[-5][1] if len(nl) > 5 else None,
                           "w13": nl[-14][1] if len(nl) > 14 else None,
                           "w52": nl[-53][1] if len(nl) > 53 else None,
                           "assets": round(f["WALCL"][-1][1] / 1000, 1),
                           "tga": round(f["WTREGEN"][-1][1] / 1000, 1),
                           "rrp": round(f["RRPONTSYD"][-1][1], 1)}
    for sid, name, win in (("DFII10", "real10y", 200), ("DGS10", "nom10y", 200),
                           ("DGS2", "nom2y", 200), ("BAMLH0A0HYM2", "hy_oas", 200),
                           ("DTWEXBGS", "dxy", 200)):
        if sid not in f:
            continue
        p = f[sid]
        v = [x[1] for x in p]
        m[name] = {"d": p[-1][0], "v": p[-1][1],
                   "ma": round(ma(p, win), 2),
                   "hi2y": max(v[-500:]), "lo2y": min(v[-500:])}
    m["dxy_src"] = "FRED DTWEXBGS (broad trade-weighted USD) — the ICE DXY is licensed"
    return m


# --------------------------------------------------------------- ETF flows
# Farside's all-data table (US$m per fund per US session; negatives in parentheses).
# Replaced SoSoValue on Nov 4, 2026: its undocumented endpoint has answered
# "interface does not exist" since Oct 9, and `etf` sat frozen at the Oct 8 session
# (d20 +1.92) for four weeks while the real trailing figure went negative.
# Farside answers 403 to the default Python-urllib User-Agent; `get` sends UA.
FARSIDE = "https://farside.co.uk/bitcoin-etf-flow-all-data/"


def parse_farside(page):
    """[(iso_date, total_usd_m)] for every COMPLETE session, oldest first.

    A session counts once IBIT has printed. Farside publishes the day's row before the
    funds report (Nov 4, 2026, 19:00 UTC: MSBT 0.0, every other fund "-", Total 0.0);
    counting it would put a fake 0.0 session into the 20-session window and push a real
    one out. IBIT is the test because it has printed every session since launch and its
    only "-" rows are market holidays (Total 0.0). Not "any fund blank": smaller funds
    have permanent one-day gaps (BTCO Jul 27, EZBC Aug 7, 2026) inside complete rows,
    and that rule dropped 20 real sessions.
    """
    import html as H, re
    tabs = re.findall(r"<table.*?</table>", page, re.S)
    if not tabs:
        return []
    cell = lambda c: H.unescape(re.sub(r"<[^>]+>", "", c)).strip()
    num = lambda c: -float(c[1:-1].replace(",", "")) if c.startswith("(") \
        else float(c.replace(",", ""))
    rows = [[cell(x) for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
            for tr in re.findall(r"<tr.*?</tr>", max(tabs, key=len), re.S)]
    head = next((r for r in rows if r and r[0] == "Date"), None)
    if not head or "IBIT" not in head or head[-1] != "Total":
        return []
    ib = head.index("IBIT")
    out = []
    for c in rows:
        try:
            d = datetime.datetime.strptime(c[0], "%d %b %Y").date().isoformat()
            if len(c) == len(head) and c[ib] != "-":
                out.append((d, num(c[-1])))
        except (ValueError, IndexError):
            continue  # header, Total row, or an unparseable cell
    out.sort()
    return out


def fetch_etf():
    raw = get(FARSIDE)
    rows = parse_farside(raw.decode("utf-8", "replace")) if raw else []
    if len(rows) < 60:
        print("  ! ETF: Farside table missing or unexpected shape", file=sys.stderr)
        return None
    B = 1e3  # US$m -> US$bn
    s = lambda n: round(sum(v for _, v in rows[-n:]) / B, 2)
    yr = str(datetime.date.today().year)
    out = {"d": rows[-1][0], "d5": s(5), "d20": s(20), "d60": s(60),
           "ytd": round(sum(v for d, v in rows if d[:4] == yr) / B, 2),
           "cum": round(sum(v for _, v in rows) / B, 1)}
    print(f"  etf 20d {out['d20']:+.2f}B  60d {out['d60']:+.2f}B  ytd {out['ytd']:+.2f}B  ({out['d']})")
    return out


# ------------------------------------------------------------------- write
# Every series each section is expected to deliver. A PARTIAL failure (e.g. the
# on-chain rate limit tripping mid-fetch) must not shrink the published dict —
# fresh values are merged OVER the previous ones, and the section is marked stale
# whenever anything expected is missing from the fresh batch. Replacing instead
# of merging once lost four of six on-chain series without any flag.
EXPECT = {"onchain": [name for _, _, name in ONCHAIN],
          "macro": ["m2", "netliq", "real10y", "nom10y", "nom2y", "hy_oas", "dxy"],
          "etf": ["d20"]}

# Freshness tolerance, in days behind today, for the sections whose cadence makes a
# calendar check meaningful. A fetch that SUCCEEDS but hands back yesterday's data is
# invisible to the completeness check above, because nothing is missing -- and on
# Aug 21, 2026 that is exactly what happened: `etf` sat a day behind the source with
# `stale: []`, so the published four-week figure read $0.94B, under the +$1.5B bar of a
# pre-registered trigger leg, after the source had already cleared it. A section is now
# stale if it is complete but old.
#
# `macro` is deliberately absent: M2 is monthly and the Fed balance-sheet series weekly,
# so one calendar rule cannot tell "late" from "not published yet" across that section.
# On-chain publishes daily and ETF flows per US trading session, hence 3 and 4 (Friday's
# print read on Tuesday is 4 days old and still current).
FRESH_DAYS = {"onchain": 3, "etf": 4}


def oldest_reading(section, block):
    """(date, age_in_days) of the OLDEST expected series in a section, or None.

    Oldest rather than newest on purpose: the question is how current the whole section
    is, and one lagging series is the failure mode worth catching.
    """
    if not block:
        return None
    dates = ([block.get("d")] if section == "etf"
             else [v.get("d") for v in block.values() if isinstance(v, dict)])
    dates = [d for d in dates if d]
    if not dates:
        return None
    d = min(dates)
    today = datetime.datetime.now(datetime.timezone.utc).date()
    return d, (today - datetime.date.fromisoformat(d)).days


def extend_series(stored, fresh, name):
    """Union a stored series with a freshly fetched one, keeping the older head.

    Why this exists: the free bitcoin-data.com window is a rolling 1,461 days, so every
    daily run returns a series whose FIRST date is one day later than yesterday's. The
    old behaviour replaced each series wholesale, which meant history.json silently lost
    its left edge every single day. That matters on a dated schedule: the Nov 21, 2022
    bottom -- the calibration's only anchor, and the source of the "95% at the confirmed
    bottom" figure in the thesis and the README -- drops out of the free window on
    **Nov 20, 2026**, in the middle of this report's own projected bottom window. When it
    did, `coreOnDate('2022-11-21')` would have started returning null, `calibNums()` with
    it, and the thesis paragraph would have rendered em-dashes where its centrepiece
    figures go. The 2022 slice is immutable history, so the fix is simply never to throw
    it away.

    Emits a contiguous daily array, because `coreAt()` in index.html indexes by
    (date - d0) in days and a gap would misalign every reading after it. Disjoint ranges
    therefore keep the fresh series alone rather than producing a plausible-looking but
    wrong array.
    """
    if not stored or not stored.get("v") or not stored.get("d0"):
        return fresh
    def spread(entry):
        d0 = datetime.date.fromisoformat(entry["d0"])
        return {d0 + datetime.timedelta(days=i): v for i, v in enumerate(entry["v"])}
    old, new = spread(stored), spread(fresh)
    # Both ends take the wider of the two series. On Sep 11, 2026 the provider served
    # four series ending Sep 4 after having served them to Sep 9, and ending at
    # max(new) deleted the five stored days; starting at min(old) would likewise drop
    # an earlier head that a token-widened window returns.
    lo, hi = min(min(old), min(new)), max(max(old), max(new))
    one = datetime.timedelta(days=1)
    if min(new) > max(old) + one or max(new) < min(old) - one:
        print(f"  ! {name}: stored and fresh ranges are disjoint "
              f"({min(old)}..{max(old)} vs {min(new)}..{max(new)}); keeping fresh only",
              file=sys.stderr)
        return fresh
    old.update(new)  # fresh wins wherever the two overlap (restatements happen)
    out, cur, missing = [], lo, 0
    while cur <= hi:
        if cur in old:
            out.append(old[cur])
        else:  # carry forward rather than shift every later index by one
            out.append(out[-1] if out else None)
            missing += 1
        cur += datetime.timedelta(days=1)
    if missing:
        print(f"  ! {name}: {missing} day(s) carried forward to keep the series "
              f"contiguous", file=sys.stderr)
    if len(out) > len(fresh["v"]):
        print(f"  {name:15} history extended {len(fresh['v'])}d -> {len(out)}d "
              f"(from {lo})")
    return {"d0": lo.isoformat(), "v": out}


def merge_latest(prev, fresh):
    """Merge fresh {name: {"d", "v"}} readings over prev without moving any backwards.

    Returns (merged, regressed): a fresh reading dated before the stored one keeps the
    stored reading, and its name is listed in `regressed` so the caller can flag the
    section stale -- the provider went backwards, which is a failure, not an update.
    """
    merged, regressed = dict(prev), []
    for name, cur in fresh.items():
        old = prev.get(name)
        if old and old.get("d") and cur.get("d") and cur["d"] < old["d"]:
            regressed.append(name)
        else:
            merged[name] = cur
    return merged, regressed


def main():
    prev = {}
    try:
        with open(os.path.join(ROOT, "data.json")) as fh:
            prev = json.load(fh)
    except Exception:
        pass

    print("on-chain:")
    onchain, hist = fetch_onchain()
    print("on-chain fallback (CoinMetrics):")
    onchain, from_cm = overlay_newer(onchain, fetch_coinmetrics())
    if from_cm:
        print(f"  newer than BGeometrics, published from CoinMetrics: {from_cm}")
    print("macro (FRED):")
    macro = build_macro(fetch_fred())
    print("etf:")
    etf = fetch_etf()

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    onchain_merged, regressed = merge_latest(prev.get("onchain", {}), onchain)
    data = {"updated": now,
            "onchain": onchain_merged,
            "macro": {**prev.get("macro", {}), **macro},
            "etf": etf or prev.get("etf")}
    # A section whose fresh batch is incomplete keeps the old values for the gaps
    # and is flagged, so the page says "stale" rather than presenting them as new.
    fresh = {"onchain": onchain, "macro": macro, "etf": etf or {}}
    data["stale"] = [k for k in EXPECT if any(n not in fresh[k] for n in EXPECT[k])]
    # ...a section whose source went backwards kept its newer values and is stale...
    if regressed and "onchain" not in data["stale"]:
        print(f"  ! onchain: source older than stored for {regressed}; "
              f"kept stored readings", file=sys.stderr)
        data["stale"].append("onchain")
    # ...and a section that came back complete but stale-dated is stale too.
    for k, tol in FRESH_DAYS.items():
        if k in data["stale"]:
            continue
        age = oldest_reading(k, data.get(k))
        if age and age[1] > tol:
            print(f"  ! {k}: oldest reading is {age[0]} ({age[1]}d old, tolerance "
                  f"{tol}d) - complete but stale", file=sys.stderr)
            data["stale"].append(k)

    with open(os.path.join(ROOT, "data.json"), "w") as fh:
        json.dump(data, fh, indent=2)

    # history.json gets the same treatment: merge fresh series over the stored
    # ones so a partial on-chain fetch never truncates the calibration's inputs.
    if hist:
        stored = {}
        try:
            with open(os.path.join(ROOT, "history.json")) as fh:
                stored = json.load(fh).get("series", {})
        except Exception:
            pass
        merged = dict(stored)
        for name, fresh in hist.items():
            merged[name] = extend_series(stored.get(name), fresh, name)
        with open(os.path.join(ROOT, "history.json"), "w") as fh:
            json.dump({"updated": now, "series": merged},
                      fh, separators=(",", ":"))
    print(f"\nwrote data.json ({len(json.dumps(data))}B)"
          + (" + history.json" if hist else "")
          + (f"  STALE: {data['stale']}" if data["stale"] else ""))


if __name__ == "__main__":
    main()
