#!/usr/bin/env python3
"""TAPE + CANDLE STUDY (read-only, practice, fees in). Does aggr.trade-style order flow, or a candle pattern, predict the 15-minute result BEYOND what the Kalshi price says?
For every round we look at 3 moments (2, 5 and 8 minutes in) and compute signals from the recorder's per-second rows:
  flow   Coinbase taker buy-vs-sell dollars (old data)          tape_all / tape_perp / tape_spot / perp_minus_spot  merged exchanges (new since 2026-12-12)
  liq    shorts wiped out minus longs wiped out (up if shorts squeezed)    oi_trend  open interest change together with the price direction
  candles: mom3, mom10 (recent 1-minute candles), rsi14_momentum, boll_fade (Bollinger stretch; bets AGAINST the stretch), engulf (a candle swallowing the one before it)
Each signal says UP or DOWN. We 'buy' that side at the real Kalshi ask, hold to the end, minus fees, and report win rate vs the price paid, edge per contract,
first half vs second half, and the OPPOSITE side's edge (a consistently negative signal is a flip candidate). Then a shuffle test: signals shuffled between rounds 40 times.
Per-day results are cached in ~/market-data/tape-cache so re-runs are fast.     python3 tape_study.py [days=14]"""
import glob, json, os, random, sys, time
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exit_learn as X
try:
    import orjson as _oj
except Exception:
    _oj = None
from hypothesis import fee
from wallet_curve import outcomes
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
CPS = (120, 300, 480)
PERP = ("okxp", "krf", "der"); SPOT = ("okxs", "bfx", "bus", "bst")

def ratio(b, s):
    return (b - s) / float(b + s) if (b + s) > 0 else None

def day_ok(p, cut):
    try:
        d = os.path.basename(p).split("-")[1][:8]
        return time.mktime(time.strptime(d, "%Y%m%d")) + 86400 >= cut
    except Exception:
        return True

def candles(pxh, t):
    cl = []
    j = len(pxh) - 1
    for m in range(15):
        tt = t - 60 * m
        while j >= 0 and pxh[j][0] > tt: j -= 1
        if j < 0: return {}
        cl.append(pxh[j][1])
    c = cl[::-1]
    rets = [(c[i + 1] - c[i]) / c[i] for i in range(len(c) - 1)]
    f = {"mom3": max(-1.0, min(1.0, sum(rets[-3:]) / 0.0006)), "mom10": max(-1.0, min(1.0, sum(rets[-10:]) / 0.0012))}
    g = sum(max(x, 0) for x in rets[-14:]) / 14.0; l = sum(max(-x, 0) for x in rets[-14:]) / 14.0
    f["rsi14_momentum"] = ((100 - 100 / (1 + g / l)) - 50) / 50.0 if l > 0 else 1.0
    mu = sum(c) / len(c); sd = (sum((x - mu) ** 2 for x in c) / len(c)) ** 0.5
    if sd > 0: f["boll_fade"] = max(-1.0, min(1.0, -((c[-1] - mu) / sd) / 2.0))
    body = c[-1] - c[-2]; prev = c[-2] - c[-3]
    if abs(body) > 1.5 * abs(prev) and body * prev < 0: f["engulf"] = 1.0 if body > 0 else -1.0
    return f

def _rows(pth):
    """Rows of a tick file; uses orjson when the Pi has it (several times faster), otherwise the normal json reader."""
    if _oj is None:
        for r in X._lines(pth): yield r
        return
    import gzip
    op = gzip.open if pth.endswith(".gz") else open
    with op(pth, "rb") as fh:
        for ln in fh:
            try: yield _oj.loads(ln)
            except Exception: pass

def extract(pth, cut):
    """One tick file -> [(t, checkpoint, features, up ask, down ask, ticker)]. Results are attached later, so a finished day can be cached."""
    pxh = deque(); state = {}; out = []
    for r in _rows(pth):
        t = r.get("t"); k = r.get("k") or {}; tk = k.get("ticker")
        if not t or t < cut or not tk or r.get("left") is None: continue
        if r.get("px"):
            pxh.append((t, float(r["px"])))
            while pxh and t - pxh[0][0] > 1300: pxh.popleft()
        st = state.get(tk)
        if st is None:
            st = state[tk] = {"win": deque(), "done": set(), "oi": deque()}
        st["win"].append((t, r.get("tape"), r.get("flow"), r.get("liq"), r.get("liq2")))
        while st["win"] and t - st["win"][0][0] > 190: st["win"].popleft()
        oi = (r.get("oi") or {}).get("oi_usd") or (r.get("oi2") or {}).get("okx_usdt_oi")
        if oi: st["oi"].append((t, oi, r.get("px")))
        while st["oi"] and t - st["oi"][0][0] > 200: st["oi"].popleft()
        el = 900 - r["left"]
        for cp in CPS:
            if cp in st["done"] or el < cp or el > cp + 20: continue
            st["done"].add(cp)
            try:
                ua = float(k.get("yes_ask_dollars") or k["yes_ask"] / 100.0); ub = float(k.get("yes_bid_dollars") or k["yes_bid"] / 100.0)
            except Exception:
                continue
            if not (0.02 < ua < 0.99 and 0.01 < ub < 0.98): continue
            f = {}
            for nm, wsec in (("60", 60), ("180", 180)):
                rows = [w for w in st["win"] if t - w[0] <= wsec]
                fb = sum((w[2] or {}).get("buy_usd", 0) for w in rows); fs = sum((w[2] or {}).get("sell_usd", 0) for w in rows)
                f["flow" + nm] = ratio(fb, fs)
                ab = as_ = pb = ps = sb = ss = 0.0
                for w in rows:
                    for ex, v in (w[1] or {}).items():
                        ab += v[0]; as_ += v[1]
                        if ex in PERP: pb += v[0]; ps += v[1]
                        if ex in SPOT: sb += v[0]; ss += v[1]
                f["tape_all" + nm] = ratio(ab, as_)
                f["tape_perp" + nm] = ratio(pb, ps)
                f["tape_spot" + nm] = ratio(sb, ss)
                if f["tape_perp" + nm] is not None and f["tape_spot" + nm] is not None:
                    f["perp_minus_spot" + nm] = f["tape_perp" + nm] - f["tape_spot" + nm]
                lg = sum((w[3] or {}).get("long_usd", 0) + (w[4] or {}).get("long_usd", 0) for w in rows)
                sh = sum((w[3] or {}).get("short_usd", 0) + (w[4] or {}).get("short_usd", 0) for w in rows)
                f["liq" + nm] = ratio(sh, lg)
            if len(st["oi"]) > 5 and st["oi"][0][2] and st["oi"][-1][2] and st["oi"][0][1]:
                d_oi = (st["oi"][-1][1] - st["oi"][0][1]) / st["oi"][0][1]; d_px = st["oi"][-1][2] - st["oi"][0][2]
                if d_oi: f["oi_trend"] = (1 if d_px > 0 else -1) * (1 if d_oi > 0 else -1) * min(1.0, abs(d_oi) * 500)
            f.update(candles(pxh, t))
            out.append((t, cp, {a: b for a, b in f.items() if b is not None}, ua, 1.0 - ub, tk))
    return out

def main():
    days = float(sys.argv[1]) if len(sys.argv) > 1 else 14
    budget = float(os.environ.get("TAPE_BUDGET", "0")); t_start = time.time(); skipped = 0
    cut = time.time() - days * 86400
    res = outcomes()
    cdir = os.path.join(D, "tape-cache"); os.makedirs(cdir, exist_ok=True)
    samples = []; rounds = set()
    for pth in sorted(glob.glob(os.path.join(D, "ticks-*.jsonl*"))):
        if not day_ok(pth, cut): continue
        day = os.path.basename(pth).split("-")[1][:8]; cf = os.path.join(cdir, day + ".json")
        rows = None
        if os.path.exists(cf) and time.strftime("%Y%m%d") != day:
            try: rows = json.load(open(cf))
            except Exception: rows = None
        if rows is None and budget and time.time() - t_start > budget:
            skipped += 1; continue                       # out of time for this run: the days already done are cached, run again to continue
        if rows is None:
            rows = extract(pth, cut)
            if time.strftime("%Y%m%d") != day and cut <= time.mktime(time.strptime(day, "%Y%m%d")):
                try: json.dump(rows, open(cf, "w"))
                except OSError: pass
        for t, cp, f, ua, da, tk in rows:
            if tk in res: samples.append((t, cp, f, ua, da, res[tk])); rounds.add(tk)
        print("  read %s: %d moments so far" % (day, len(samples)), file=sys.stderr, flush=True)
    if skipped: print("PARTIAL RUN: %d days not read yet (time budget). Run again; finished days are cached." % skipped)
    samples.sort(key=lambda s: s[0]); half = len(samples) // 2
    print("TAPE + CANDLE STUDY: %d round-moments from %d rounds, last %g days. Merged-exchange tape signals exist only since the recorder update (2026-12-12), so they have fewer rows." % (len(samples), len(rounds), days))
    idx = list(enumerate(samples))
    def evaluate(sig, thr, rows, flip=False):
        out = []
        for i, (t, cp, f, ua, da, rs) in rows:
            v = f.get(sig)
            if v is None or abs(v) < thr: continue
            side = "UP" if (v > 0) != flip else "DOWN"; px = ua if side == "UP" else da; w = 1.0 if rs == side else 0.0
            out.append((i, w - px - fee(px), px, w))
        return out
    mean = lambda z: sum(x[1] for x in z) / len(z) if z else 0.0
    def passes(e):
        a = [x for x in e if x[0] < half]; b = [x for x in e if x[0] >= half]
        return len(e) >= 80 and len(a) >= 40 and len(b) >= 40 and mean(e) > 0 and mean(a) > 0 and mean(b) > 0, a, b
    sigs = sorted({k for s in samples for k in s[2]})
    print("\nEdge = average profit per contract (dollars) after the Kalshi ask and fee, buying the side the signal points to, one buy per round-moment. OPPOSITE = same rule on the other side.")
    print("  %-19s %5s %6s %6s %7s %8s %9s %9s %9s" % ("signal", "thr", "n", "win%", "avg px", "edge", "1st half", "2nd half", "OPPOSITE"))
    found = []
    for sig in sigs:
        for thr in (0.1, 0.2, 0.35, 0.5):
            e = evaluate(sig, thr, idx)
            if len(e) < 80: continue
            ok, a, b = passes(e); opp = evaluate(sig, thr, idx, flip=True)
            print("  %-19s %5.2f %6d %5.1f%% %7.2f %+8.3f %+9.3f %+9.3f %+9.3f" % (sig, thr, len(e), 100 * sum(x[3] for x in e) / len(e), sum(x[2] for x in e) / len(e), mean(e), mean(a), mean(b), mean(opp)))
            if ok: found.append((mean(e), sig, thr, len(e), mean(a), mean(b)))
    print("\nCANDIDATES (edge > 0 overall and in BOTH halves, 80+ round-moments): %d" % len(found))
    for l in sorted(found, reverse=True)[:12]: print("  %-19s thr %.2f n %d edge %+.3f halves %+.3f / %+.3f" % (l[1], l[2], l[3], l[0], l[4], l[5]))
    rng = random.Random(3); hits = 0; tries = 40
    for _ in range(tries):
        sh = [s[2] for s in samples]; rng.shuffle(sh)
        fake = [(i, (s[0], s[1], sh[i], s[3], s[4], s[5])) for i, s in idx]
        for sig in sigs:
            for thr in (0.1, 0.2, 0.35, 0.5):
                e = evaluate(sig, thr, fake)
                if len(e) >= 80 and passes(e)[0]: hits += 1
    print("SHUFFLE CHECK: with signals shuffled between rounds, the same filter finds %.1f candidates per run on average (%d runs). Real: %d. Only a real count clearly above the shuffled one is worth a forward test." % (hits / float(tries), tries, len(found)))

if __name__ == "__main__":
    main()
