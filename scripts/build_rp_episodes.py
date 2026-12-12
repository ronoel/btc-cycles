#!/usr/bin/env python3
"""Generate (or verify) the RPH constant in index.html: each past bottom's stretch under the Realized Price.

Finished history, so it is committed rather than fetched at page load, like D1-D3 (build_cycles.py).

    python3 scripts/build_rp_episodes.py            # rewrite the RPH line in index.html
    python3 scripts/build_rp_episodes.py --verify   # check it, exit 1 on drift
    python3 scripts/build_rp_episodes.py --print    # dump the line, touch nothing

Source: CoinMetrics community API, daily PriceUSD and CapMVRVCur (close at 00:00 UTC); Realized Price =
PriceUSD / MVRV, the same identity build_data.py's CoinMetrics fallback uses. Everything is on DAILY CLOSES.

Each episode is a fixed window from its first close under the Realized Price to its last one before the
lasting recovery (EPISODES below, read off the run list printed by --print). Day 0 = the window's first close.
Per episode the page gets:
  a   day 0 (ISO)               lo  day of the lowest close     lp  that close vs Realized Price, % (1 dp)
  p   the lowest close, USD (2 dp)    b   closes under the RP in the window      e  day of the last close under
  r   runs under the RP, [[from, to], ...] in days     s  close/RP - 1 in %, 1 dp, days S0..S1 (null = no data)
Mar 2020 (6 closes under, -12%) is left out: a crash, not a cycle bottom (ANALYSIS-LOG.md, Dec 12, 2026).
"""
import json, re, sys, os, datetime, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, "index.html")
UA = {"User-Agent": "btc-cycles/1.0 (+https://github.com/ronoel/btc-cycles)"}
URL = ("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc"
       "&metrics=CapMVRVCur,PriceUSD&frequency=1d&page_size=10000")
S0, S1 = -30, 400
# label, page colour slot (-1 = muted: 2011 predates the page's cycle 1), first close under, last close under
EPISODES = [("2011", -1, "2011-09-09", "2012-04-08"),
            ("2015", 0, "2014-10-04", "2015-10-22"),
            ("2018", 1, "2018-11-19", "2019-04-01"),
            ("2022", 2, "2022-06-13", "2023-01-12")]


def fetch():
    rows, url = [], URL
    while url:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            d = json.load(r)
        rows += d["data"]
        url = d.get("next_page_url")
    out = {}
    for r in rows:
        try:
            out[r["time"][:10]] = float(r["PriceUSD"]) / float(r["CapMVRVCur"]), float(r["PriceUSD"])
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            continue
    return out          # {date: (realized_price, close)}


def day(s, n):
    return (datetime.date.fromisoformat(s) + datetime.timedelta(days=n)).isoformat()


def episode(px, name, col, a, b):
    span = (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
    win = [(n, px.get(day(a, n))) for n in range(span + 1)]
    under = [n for n, v in win if v and v[1] < v[0]]
    runs = []
    for n in under:
        if runs and runs[-1][1] == n - 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    lo = min((n for n, v in win if v), key=lambda n: win[n][1][1])
    rp, close = win[lo][1]
    s = []
    for n in range(S0, S1 + 1):
        v = px.get(day(a, n))
        s.append(round((v[1] / v[0] - 1) * 100, 1) if v else None)
    return {"y": name, "c": col, "a": a, "lo": lo, "lp": round((close / rp - 1) * 100, 1), "p": round(close, 2),
            "b": len(under), "e": span, "r": runs, "s": s}


def line(eps):
    return "const RPH=" + json.dumps(eps, separators=(",", ":")) + ";"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--write"
    px = fetch()
    eps = [episode(px, *e) for e in EPISODES]
    for e in eps:
        print(f"{e['y']}: low day {e['lo']} {e['lp']}% ${e['p']}, {e['b']} closes under, last day {e['e']}",
              file=sys.stderr)
    new = line(eps)
    html = open(HTML, encoding="utf-8").read()
    if mode == "--print":
        print(new)
        return 0
    cur = re.search(r"^const RPH=(.*);$", html, re.M)
    if mode == "--verify":
        if not cur:
            print("FAIL — no RPH line in index.html", file=sys.stderr)
            return 1
        have, bad = json.loads(cur.group(1)), []
        for h, e in zip(have, eps):
            for k in ("y", "c", "a", "lo", "b", "e", "r"):
                if h[k] != e[k]:
                    bad.append(f"{e['y']}.{k}: {h[k]} vs {e[k]}")
            dev = max((abs(x - y) for x, y in zip(h["s"], e["s"]) if x is not None and y is not None), default=0)
            if dev > 0.3 or abs(h["lp"] - e["lp"]) > 0.3:
                bad.append(f"{e['y']}: series off by {dev:.1f} p.p.")
        if len(have) != len(eps) or bad:
            print("FAIL —", bad or "episode count", "— run `python3 scripts/build_rp_episodes.py`.", file=sys.stderr)
            return 1
        print("OK", file=sys.stderr)
        return 0
    if not cur:
        raise SystemExit("no `const RPH=` line in index.html to replace")
    open(HTML, "w", encoding="utf-8").write(html[:cur.start()] + new + html[cur.end():])
    print("index.html: RPH rewritten", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
