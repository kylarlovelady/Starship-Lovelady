#!/usr/bin/env python3
"""NEWS TEST (Ledger, 2026-12-21). Question: do headlines move Bitcoin BEFORE the price does? Read-only; reads ~/market-data (news.jsonl, history/btc1m.jsonl, snapshots.jsonl).
For each group of headlines (bad, good, shock-tagged, fed/inflation, bitcoin-tagged) it keeps one event per 30 minutes (so 100 copies of one story count once), then measures
  pre  = BTC move in the 15 minutes BEFORE the headline (signed with the headline direction): positive means price already moved, news came after
  post = BTC move 5, 15, 60 minutes AFTER (signed): positive means price kept going the way the headline said
and compares each with all-times baseline (same signed move at every 5-minute point, so drift and time of day are not mistaken for news).
z = (event mean - baseline mean) / standard error. |z| under 2 is noise. Practice research only; nothing here trades.
  python3 news_test.py"""
import json, os, sys, time, math, statistics as st
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
GAP = 1800   # one event per 30 minutes per group
GROUPS = [   # (name, direction, test(row))
    ("bad (score<=-1)", -1, lambda r: r["score"] <= -1), ("good (score>=1)", 1, lambda r: r["score"] >= 1),
    ("bad crypto feeds", -1, lambda r: r["score"] <= -1 and r["cat"] == "crypto"), ("good crypto feeds", 1, lambda r: r["score"] >= 1 and r["cat"] == "crypto"),
    ("bad strong (<=-2)", -1, lambda r: r["score"] <= -2), ("good strong (>=2)", 1, lambda r: r["score"] >= 2),
    ("shock tags (outage/cyber/bank/war), bad", -1, lambda r: bool({"outage", "cyber", "bank", "war"} & set(r["tags"])) and r["score"] <= 0),
    ("fed/inflation/tariff, bad", -1, lambda r: bool({"fed", "inflation", "tariff"} & set(r["tags"])) and r["score"] <= -1),
    ("fed/inflation/tariff, good", 1, lambda r: bool({"fed", "inflation", "tariff"} & set(r["tags"])) and r["score"] >= 1),
    ("bitcoin-tagged, bad", -1, lambda r: "bitcoin" in r["tags"] and r["score"] <= -1), ("bitcoin-tagged, good", 1, lambda r: "bitcoin" in r["tags"] and r["score"] >= 1)]

def load_px():
    px = {}
    for ln in open(os.path.join(D, "history", "btc1m.jsonl")):
        try:
            for t, c in json.loads(ln)["r"]: px[int(t) // 60 * 60] = float(c)
        except Exception: pass
    try:
        for ln in open(os.path.join(D, "snapshots.jsonl")):
            try: r = json.loads(ln); px[int(r["t"]) // 60 * 60] = float(r["price"])
            except Exception: pass
    except OSError: pass
    return px

def at(px, t):
    """price at time t (last known price within 5 minutes before it) or None"""
    t = int(t) // 60 * 60
    for k in range(6):
        if t - 60 * k in px: return px[t - 60 * k]
    return None

def move(px, t0, t1):
    a, b = at(px, t0), at(px, t1)
    return None if not a or not b else 100.0 * (b - a) / a

def stats(v):
    v = [x for x in v if x is not None]
    if len(v) < 2: return len(v), 0.0, 0.0
    return len(v), st.mean(v), st.pstdev(v)

def main():
    px = load_px()
    if len(px) < 500: print("not enough BTC price history (%d points)" % len(px)); return
    lo, hi = min(px), max(px)
    rows = []
    try:
        for ln in open(os.path.join(D, "news.jsonl")):
            try:
                r = json.loads(ln); t = r.get("pub") or r["seen"]
                if r.get("pub") and r["pub"] > r["seen"] + 600: t = r["seen"]       # a feed clock in the future is not trusted
                r["t"] = int(t); rows.append(r)
            except Exception: pass
    except OSError: print("no news.jsonl"); return
    rows = [r for r in rows if lo + 900 <= r["t"] <= hi - 3600]
    rows.sort(key=lambda r: r["t"])
    print("NEWS TEST. %d headlines inside the price history (%s to %s). Run %s" % (len(rows), time.strftime("%b %d", time.localtime(lo)), time.strftime("%b %d", time.localtime(hi)), time.strftime("%a %d %H:%M")))
    print("signed % moves: pre = 15 min BEFORE the headline, +5/+15/+60 = after; base = same signed move at every 5-minute point; z = (event - base) / standard error; |z| < 2 = noise\n")
    print("%-42s %5s | %-22s %-22s %-22s %-22s" % ("group (one event per 30 min)", "n", "pre15 mean (z)", "+5 min mean (z)", "+15 min mean (z)", "+60 min mean (z)"))
    grid = list(range(lo // 300 * 300 + 900, hi - 3600, 300))
    for name, d, test in GROUPS:
        ev = []; last = -10 ** 12
        for r in rows:
            if test(r) and r["t"] - last >= GAP: ev.append(r["t"]); last = r["t"]
        cells = []
        for a, b in ((-900, 0), (0, 300), (0, 900), (0, 3600)):
            e = [None if (m := move(px, t + a, t + b)) is None else m * d for t in ev]
            bs = [None if (m := move(px, t + a, t + b)) is None else m * d for t in grid]
            n, me, _ = stats(e); nb, mb, sb = stats(bs)
            z = (me - mb) / (sb / math.sqrt(n)) if n >= 2 and sb > 0 else 0.0
            cells.append("%+.3f%% (z %+.1f)" % (me, z) if n >= 2 else "n/a")
        print("%-42s %5d | %-22s %-22s %-22s %-22s" % (name, len(ev), *cells))
    print("\nReading it: a real 'news moves price first' edge needs +5/+15 min z of 2 or more AND pre15 near zero, on groups with n 30 or more. Many groups are tested, so one z around 2 by luck is expected; judge only a repeat on later days.")

if __name__ == "__main__":
    main()
