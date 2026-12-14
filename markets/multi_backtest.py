#!/usr/bin/env python3
"""MULTI-MARKET BACKTEST (read-only, practice only, fees in). Runs the strategy ideas on Kalshi's own price history of every 15-minute market: gold, silver, oil, copper, gas, currencies, rates, S&P, and Bitcoin as the reference.
Data: settled rounds + 1-minute bid/ask candles from Kalshi's public API, cached in ~/market-data/history/m15/<series>.jsonl (only new rounds are fetched).
Strategies = entry minute x side rule x exit rule:
  entry: 14, 12, 10, 8, 6, 4, 2 minutes before the close.   side: fav (the favourite), dog (the cheap long-shot = the biggest multiplier), prev_same / prev_opp (same or opposite as the last round's result),
         mom_with / mom_fade (the price moved 4c+ in the last 3 minutes: bet with it / against it), eng_with / eng_fade (a minute candle swallowing the one before it: with / against)
  exit: hold to the end, or sell at +10%, +25%, +40%, +50% on the money bet, or +25% with a -40% loss cut. Selling uses the bid minute by minute (conservative: no intra-minute highs).
Reports per market and pooled, per New York session (weekday/weekend x overnight, London, NY open, NY afternoon, evening). With ~5,000 strategy-market tests and ~50,000 session cells, luck alone produces many 'winners':
a result counts only if t >= 3.5 (whole market) or t >= 4 (session cell, 120+ bets) AND both halves of the history are positive.
   python3 multi_backtest.py fetch SECONDS [days=7]     python3 multi_backtest.py report"""
import collections, json, math, os, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backfill as B
BASE = B.BASE
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
H = os.path.join(D, "history", "m15")
NY = ZoneInfo("America/New_York")
SERIES = ["KXGOLD15M", "KXBTC15M", "KXWTI15M", "KXBRENT15M", "KXSILVER15M", "KXCOPPER15M", "KXNATGAS15M", "KXPLATINUM15M", "KXPALLADIUM15M",
          "KXEURUSD15M", "KXGBPUSD15M", "KXAUDUSD15M", "KXUSDJPY15M", "KXINX15M", "KXNDQ15M", "KX10YRRATE15M"]
ENTRY = (14, 12, 10, 8, 6, 4, 2)
SIDES = ("fav", "dog", "prev_same", "prev_opp", "mom_with", "mom_fade", "eng_with", "eng_fade",
         "vsp_with", "vsp_fade", "vhi_fav", "vhi_dog", "vlo_fav", "vlo_dog", "vhi_mom", "vlo_mom", "vhi_eng", "vsp_fav")
EXITS = (("hold", None, None), ("tp10", 0.10, None), ("tp25", 0.25, None), ("tp40", 0.40, None), ("tp50", 0.50, None), ("tp25_sl40", 0.25, 0.40))

def fee(p): return 0.07 * p * (1 - p)

def fetch(secs, days):
    os.makedirs(H, exist_ok=True); t_end = time.time() + secs; added = 0
    for s in SERIES:
        if time.time() > t_end: break
        path = os.path.join(H, s + ".jsonl"); have = B._have(path, "ticker")
        cutoff = int(time.time() - days * 86400); rows = []; cur = None
        try:
            while len(rows) < 3000:
                d = B._get(BASE + "/markets?series_ticker=%s&status=settled&limit=1000&min_close_ts=%d" % (s, cutoff) + ("&cursor=" + cur if cur else ""))
                rows += d.get("markets", []); cur = d.get("cursor")
                if not cur or not d.get("markets"): break
        except Exception as e:
            print("list failed", s, str(e)[:60]); continue
        todo = sorted([m for m in rows if m.get("result") in ("yes", "no") and m["ticker"] not in have], key=lambda m: -B._epoch(m["close_time"]))
        n = 0
        with open(path, "a") as f:
            for m in todo:
                if time.time() > t_end: break
                close = B._epoch(m["close_time"]); c = []
                for pth in ("/series/%s/markets/%s/candlesticks" % (s, m["ticker"]), "/historical/markets/%s/candlesticks" % m["ticker"]):
                    try:
                        d = B._get(BASE + pth + "?start_ts=%d&end_ts=%d&period_interval=1" % (close - 960, close + 60))
                        c = [x for x in (B.parse_candle(z) for z in d.get("candlesticks", [])) if x]
                        if c: break
                    except Exception:
                        pass
                f.write(json.dumps({"ticker": m["ticker"], "close": close, "res": 1 if m["result"] == "yes" else 0, "c": c}) + "\n"); n += 1; added += 1
                time.sleep(0.11)
        print("%-16s cached +%d, still to fetch %d" % (s, n, max(0, len(todo) - n)), flush=True)
    print("fetched %d rounds this run" % added)

def load(s):
    out = []
    try:
        for l in open(os.path.join(H, s + ".jsonl")):
            try: r = json.loads(l)
            except ValueError: continue
            if r["c"]: out.append(r)
    except OSError:
        pass
    out.sort(key=lambda r: r["close"]); return out

def state(rows, close, mins):
    """(bid, ask) of the last candle that ended at or before close - mins*60 (within 90 s), else None."""
    tgt = close - mins * 60; best = None
    for r in rows:
        if r[0] <= tgt and tgt - r[0] <= 90: best = r
    return (best[1], best[2]) if best else None

def cumvol(rnd, ent):
    tgt = rnd["close"] - ent * 60
    return sum(r[4] for r in rnd["c"] if r[0] <= tgt)

def lastvol(rnd, ent):
    """(volume of the last minute, mean volume of the earlier minutes) at the entry moment"""
    tgt = rnd["close"] - ent * 60
    v = [r[4] for r in rnd["c"] if r[0] <= tgt]
    if len(v) < 3: return None
    return v[-1], sum(v[:-1]) / (len(v) - 1)

def decide(rnd, prev, ent, side, vr=None):
    """vr = cumulative volume so far / median of the previous 100 rounds at the same minute (None if unknown)"""
    """-> 'U', 'D' or None"""
    rows = rnd["c"]; st = state(rows, rnd["close"], ent)
    if not st: return None
    b, a = st
    if a - b > 0.10 or a > 0.97 or b < 0.03: return None
    mid = (a + b) / 2.0
    if side == "fav": return "U" if mid > 0.5 else "D" if mid < 0.5 else None
    if side == "dog": return "D" if mid > 0.5 else "U" if mid < 0.5 else None
    if side in ("prev_same", "prev_opp"):
        if prev is None: return None
        s = "U" if prev["res"] else "D"
        return s if side == "prev_same" else ("D" if s == "U" else "U")
    if side.startswith("v"):
        hi = vr is not None and vr >= 1.5; lo = vr is not None and vr <= 0.6
        if side in ("vsp_with", "vsp_fade", "vsp_fav"):
            lv = lastvol(rnd, ent); s1 = state(rows, rnd["close"], ent + 1)
            if not lv or not s1 or lv[1] <= 0 or lv[0] < 2.5 * lv[1]: return None
            mv = mid - (s1[0] + s1[1]) / 2.0
            if side == "vsp_fav": return "U" if mid > 0.5 else "D"
            if abs(mv) < 0.02: return None
            up = mv > 0
            if side == "vsp_fade": up = not up
            return "U" if up else "D"
        if side in ("vhi_fav", "vhi_dog") and hi: return ("U" if mid > 0.5 else "D") if side == "vhi_fav" else ("D" if mid > 0.5 else "U")
        if side in ("vlo_fav", "vlo_dog") and lo: return ("U" if mid > 0.5 else "D") if side == "vlo_fav" else ("D" if mid > 0.5 else "U")
        if side in ("vhi_mom", "vlo_mom", "vhi_eng"):
            if not ((side != "vlo_mom" and hi) or (side == "vlo_mom" and lo)): return None
            return decide(rnd, prev, ent, "eng_with" if side == "vhi_eng" else "mom_with")
        return None
    s0 = state(rows, rnd["close"], ent + 3)
    if side.startswith("mom"):
        if not s0: return None
        mv = mid - (s0[0] + s0[1]) / 2.0
        if abs(mv) < 0.04: return None
        up = mv > 0
        if side == "mom_fade": up = not up
        return "U" if up else "D"
    s1 = state(rows, rnd["close"], ent + 1); s2 = state(rows, rnd["close"], ent + 2)
    if not (s1 and s2): return None
    m0, m1, m2 = mid, (s1[0] + s1[1]) / 2.0, (s2[0] + s2[1]) / 2.0
    body, prv = m0 - m1, m1 - m2
    if abs(body) > 1.5 * abs(prv) and body * prv < 0 and abs(body) >= 0.03:
        up = body > 0
        if side == "eng_fade": up = not up
        return "U" if up else "D"
    return None

def result(rnd, ent, s, tp, sl):
    """return per dollar bet after fees"""
    rows = rnd["c"]; st = state(rows, rnd["close"], ent); b, a = st
    cost = a if s == "U" else 1.0 - b
    if cost < 0.03 or cost > 0.97: return None
    t_in = rnd["close"] - ent * 60
    if tp is not None or sl is not None:
        for r in rows:
            if r[0] <= t_in + 30 or r[0] > rnd["close"] - 30: continue
            v = r[1] if s == "U" else 1.0 - r[2]
            if tp is not None and v >= cost * (1 + tp): return (v - fee(v) - cost - fee(cost)) / cost
            if sl is not None and v <= cost * (1 - sl): return (v - fee(v) - cost - fee(cost)) / cost
    win = (rnd["res"] == 1) == (s == "U")
    return ((1.0 if win else 0.0) - cost - fee(cost)) / cost

def sess(close):
    d = datetime.fromtimestamp(close, NY); h = d.hour + d.minute / 60.0
    k = 0 if (h >= 20 or h < 3) else 1 if h < 9.5 else 2 if h < 12 else 3 if h < 16 else 4
    wk = d.weekday() if h >= 3 else (d.weekday() - 1) % 7
    return ("Wkday" if wk < 5 else "Wkend") + " " + ["overnight", "London", "NY open", "NY pm", "evening"][k]

def stats(v):
    n = len(v)
    if n < 2: return n, 0.0, 0.0
    m = sum(v) / n; sd = (sum((x - m) ** 2 for x in v) / (n - 1)) ** 0.5
    return n, m, (m / (sd / math.sqrt(n)) if sd > 0 else 0.0)

def report():
    allres = {}                       # (series, strat) -> [(close, ret)]
    info = {}
    for s in SERIES:
        rr = load(s)
        if len(rr) < 60: continue
        sp = sorted((r["c"][len(r["c"]) // 2][2] - r["c"][len(r["c"]) // 2][1]) for r in rr)
        info[s] = (len(rr), sp[len(sp) // 2])
        for ent in ENTRY:
            cv = [cumvol(r, ent) for r in rr]
            vrs = []
            for i in range(len(rr)):
                w = sorted(cv[max(0, i - 100):i]); m = w[len(w) // 2] if len(w) >= 20 else 0
                vrs.append(cv[i] / m if m > 0 else None)
            for side in SIDES:
                decs = []
                for i, r in enumerate(rr):
                    sd = decide(r, rr[i - 1] if i else None, ent, side, vrs[i])
                    if sd: decs.append((r, sd))
                if len(decs) < 40: continue
                for ex, tp, sl in EXITS:
                    out = []
                    for r, sd in decs:
                        x = result(r, ent, sd, tp, sl)
                        if x is not None: out.append((r["close"], x))
                    if len(out) >= 40: allres[(s, "%s@%d %s" % (side, ent, ex))] = out
    print("MULTI-MARKET BACKTEST. Markets with 60+ rounds cached:", ", ".join("%s %d rounds (median spread %.0fc)" % (k[2:-3] if k.endswith("15M") else k, v[0], 100 * v[1]) for k, v in info.items()))
    tests = len(allres)
    print("%d strategy x market tests. A result is real only if t >= 3.5 and both halves positive (luck alone gives many t of 2 to 3 when this many things are tried)." % tests)
    def row(k, out):
        n, m, t = stats([x for _, x in out]); h = len(out) // 2
        a = sum(x for _, x in out[:h]) / max(1, h); b = sum(x for _, x in out[h:]) / max(1, len(out) - h)
        w = 100.0 * sum(1 for _, x in out if x > 0) / n
        return (t, k, n, m, w, a, b)
    rows = [row(k, v) for k, v in allres.items()]
    print("\nA) BEST 20 strategy x market (return per dollar bet after fees; t-stat; win%; first/second half mean)")
    print("  %-10s %-24s %6s %8s %7s %6s %8s %8s" % ("market", "strategy", "bets", "return", "t", "win%", "1st half", "2nd half"))
    for t, k, n, m, w, a, b in sorted(rows, key=lambda r: -r[0])[:20]:
        print("  %-10s %-24s %6d %+7.1f%% %7.2f %5.0f%% %+7.1f%% %+7.1f%%" % (k[0][2:-3], k[1], n, 100 * m, t, w, 100 * a, 100 * b))
    ok = [r for r in rows if r[0] >= 3.5 and r[5] > 0 and r[6] > 0]
    print("\nB) PASS the bar (t >= 3.5 and both halves positive): %d of %d tests" % (len(ok), tests))
    for t, k, n, m, w, a, b in sorted(ok, key=lambda r: -r[0])[:25]:
        print("  %-10s %-24s %6d %+7.1f%% t %.2f win %.0f%% halves %+.1f%% / %+.1f%%" % (k[0][2:-3], k[1], n, 100 * m, t, w, 100 * a, 100 * b))
    print("\nC) POOLED across all markets, per strategy (best 12 by t, then the 6 worst = the opposite side to test)")
    pool = collections.defaultdict(list)
    for (s, st), out in allres.items(): pool[st] += [x for _, x in out]
    pr = sorted(((stats(v), st) for st, v in pool.items()), key=lambda z: -z[0][2])
    for (n, m, t), st in pr[:12] + pr[-6:]:
        print("  %-24s %6d bets %+7.1f%%  t %.2f" % (st, n, 100 * m, t))
    print("\nD) PER-SESSION CELLS passing (120+ bets, t >= 4, both halves positive); %s" % "luck would give about 1 in 30,000 at this bar")
    cells = collections.defaultdict(list)
    for (s, st), out in allres.items():
        for c, x in out: cells[(s, st, sess(c))].append((c, x))
    hits = []
    for k, v in cells.items():
        if len(v) < 120: continue
        v.sort(); n, m, t = stats([x for _, x in v]); h = len(v) // 2
        a = sum(x for _, x in v[:h]) / h; b = sum(x for _, x in v[h:]) / (len(v) - h)
        if t >= 4 and a > 0 and b > 0: hits.append((t, k, n, m, a, b))
    print("  %d cells pass of %d cells with 120+ bets" % (len(hits), sum(1 for v in cells.values() if len(v) >= 120)))
    for t, k, n, m, a, b in sorted(hits, reverse=True)[:25]:
        print("  %-9s %-22s %-18s %5d bets %+6.1f%% t %.2f halves %+.1f%% / %+.1f%%" % (k[0][2:-3], k[1], k[2], n, 100 * m, t, 100 * a, 100 * b))
    print("\nE) SESSIONS in general (all strategies and markets pooled, return per dollar): is any time of day easier?")
    ss = collections.defaultdict(list)
    for (s, st, se), v in cells.items(): ss[se] += [x for _, x in v]
    for se, v in sorted(ss.items()):
        n, m, t = stats(v); print("  %-20s %8d bets %+6.1f%%" % (se, n, 100 * m))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "fetch":
        fetch(float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 7)
    else:
        report()
