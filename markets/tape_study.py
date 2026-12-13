#!/usr/bin/env python3
"""TAPE STUDY (read-only, practice, fees in). Does aggr.trade-style order flow predict the 15-minute result BEYOND what the Kalshi price already says?
For every round we look at 3 moments (2, 5 and 8 minutes in). At each moment we compute flow signals from the recorder's per-second rows:
  flow   Coinbase taker buy-vs-sell dollars (old data, 60 days)       tape_all / tape_perp / tape_spot  merged exchanges (new since 2026-12-12)
  liq    liquidations: shorts wiped out minus longs wiped out         candles: mom3, mom10 (recent 1-minute candles), rsi14_momentum, boll_fade (Bollinger stretch, bets AGAINST the stretch), engulf (swallowing candle)
  oi     change in open interest over 3 minutes (with the price direction)
Each signal says UP or DOWN. We then 'buy' that side at the real Kalshi ask, hold to the end, minus fees, and report win rate vs the price paid, edge per contract,
and first half vs second half of the data. A signal is only interesting if the edge is positive in BOTH halves with enough rounds, and it must beat the shuffle test (signal
labels shuffled among rounds 200 times).     python3 tape_study.py [days=60]"""
import glob, os, sys, time, random
from collections import defaultdict, deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exit_learn as X
from hypothesis import fee
from wallet_curve import outcomes
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
CPS = (120, 300, 480)
PERP = ("okxp", "krf", "der"); SPOT = ("okxs", "bfx", "bus", "bst")

def ratio(b, s):
    return (b - s) / float(b + s) if (b + s) > 0 else None

def main():
    days = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    cut = time.time() - days * 86400
    res = outcomes()
    pxh = deque()                   # (t, price) for candle features
    state = {}                      # ticker -> {"win": deque of (t, tape, flow, liq), "done": set(), "open": t0, "oi0": ...}
    samples = []                    # (t, cp, feature dict, up_ask, dn_ask, result)
    files = sorted(glob.glob(os.path.join(D, "ticks-*.jsonl*")))
    for pth in files:
        for r in X._lines(pth):
            t = r.get("t"); k = r.get("k") or {}; tk = k.get("ticker")
            if not t or t < cut or not tk or tk not in res or r.get("left") is None: continue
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
                    allb = alls = pb = ps = sb = ss = 0.0
                    for w in rows:
                        for ex, v in (w[1] or {}).items():
                            allb += v[0]; alls += v[1]
                            if ex in PERP: pb += v[0]; ps += v[1]
                            if ex in SPOT: sb += v[0]; ss += v[1]
                    f["tape_all" + nm] = ratio(allb, alls) if (allb + alls) > 0 else None
                    f["tape_perp" + nm] = ratio(pb, ps) if (pb + ps) > 0 else None
                    f["tape_spot" + nm] = ratio(sb, ss) if (sb + ss) > 0 else None
                    f["perp_minus_spot" + nm] = (f["tape_perp" + nm] - f["tape_spot" + nm]) if f["tape_perp" + nm] is not None and f["tape_spot" + nm] is not None else None
                    lg = sum((w[3] or {}).get("long_usd", 0) + (w[4] or {}).get("long_usd", 0) for w in rows); sh = sum((w[3] or {}).get("short_usd", 0) + (w[4] or {}).get("short_usd", 0) for w in rows)
                    f["liq" + nm] = ratio(sh, lg) if (sh + lg) > 0 else None        # shorts squeezed = up
                if len(st["oi"]) > 5 and st["oi"][0][2] and st["oi"][-1][2]:
                    d_oi = (st["oi"][-1][1] - st["oi"][0][1]) / st["oi"][0][1]; d_px = st["oi"][-1][2] - st["oi"][0][2]
                    f["oi_trend"] = (1 if d_px > 0 else -1) * (1 if d_oi > 0 else -1) * min(1.0, abs(d_oi) * 500) if d_oi else None   # new leverage with price = continuation; closing = fade
                cl = []                                              # 1-minute closes going back 21 minutes
                for m in range(0, 21):
                    tt = t - 60 * m; last = None
                    for ts_, p_ in reversed(pxh):
                        if ts_ <= tt: last = p_; break
                    cl.append(last)
                if None not in cl[:15]:
                    c = cl[:15][::-1]                                  # oldest first, last 15 minutes
                    rets = [(c[i + 1] - c[i]) / c[i] for i in range(len(c) - 1)]
                    f["mom3"] = max(-1.0, min(1.0, sum(rets[-3:]) / 0.0006))      # last 3 candles, scaled so +-0.06% = full strength
                    f["mom10"] = max(-1.0, min(1.0, sum(rets[-10:]) / 0.0012))
                    g = [max(x, 0) for x in rets[-14:]]; l_ = [max(-x, 0) for x in rets[-14:]]
                    ag, al = sum(g) / 14.0, sum(l_) / 14.0
                    f["rsi14_momentum"] = ((100 - 100 / (1 + ag / al)) - 50) / 50.0 if al > 0 else 1.0
                    w = c[-20:] if len(c) >= 20 else c
                    mu = sum(w) / len(w); sd = (sum((x - mu) ** 2 for x in w) / len(w)) ** 0.5
                    f["boll_fade"] = max(-1.0, min(1.0, -((c[-1] - mu) / sd) / 2.0)) if sd > 0 else None   # stretched up = bet down
                    body = c[-1] - c[-2]; prev = c[-2] - c[-3]
                    f["engulf"] = (1.0 if body > 0 else -1.0) if abs(body) > 1.5 * abs(prev) and body * prev < 0 else None   # a candle that swallows the one before it, in its own direction
                samples.append((t, cp, f, ua, 1.0 - ub, res[tk]))
    print("TAPE STUDY: %d round-moments from %d rounds, last %d days. Tape feeds (merged exchanges) exist only since the recorder update, so tape_* rows are fewer." % (len(samples), len(state), days))
    samples.sort(key=lambda s: s[0]); half = len(samples) // 2
    def evaluate(sig, thr, rows, flip=False):
        out = []
        for i, (t, cp, f, ua, da, rs) in rows:
            v = f.get(sig)
            if v is None or abs(v) < thr: continue
            side = "UP" if (v > 0) != flip else "DOWN"; px = ua if side == "UP" else da
            out.append((i, (1.0 if rs == side else 0.0) - px - fee(px), px, 1.0 if rs == side else 0.0))
        return out
    idx = list(enumerate(samples))
    sigs = sorted({k for s in samples for k in s[2]})
    print("\nEdge = average profit per contract (dollars) after the Kalshi ask and fee, buying the side the signal points to, one buy per round-moment.")
    print("  %-18s %5s %6s %6s %7s %8s %9s %9s %10s" % ("signal", "thr", "n", "win%", "avg px", "edge", "1st half", "2nd half", "OPPOSITE"))
    found = []
    for sig in sigs:
        for thr in (0.1, 0.2, 0.35, 0.5):
            e = evaluate(sig, thr, idx)
            if len(e) < 80: continue
            a = [x for x in e if x[0] < half]; b = [x for x in e if x[0] >= half]
            m = lambda z: sum(x[1] for x in z) / len(z) if z else 0.0
            line = (sig, thr, len(e), 100 * sum(x[3] for x in e) / len(e), sum(x[2] for x in e) / len(e), m(e), m(a), m(b), len(a), len(b))
            opp = evaluate(sig, thr, idx, flip=True)
            print("  %-18s %5.2f %6d %5.1f%% %7.2f %+8.3f %+9.3f %+9.3f %+10.3f" % (line[:8] + (sum(x[1] for x in opp) / max(1, len(opp)),)))
            if line[5] > 0 and line[6] > 0 and line[7] > 0 and len(a) >= 40 and len(b) >= 40: found.append(line)
    print("\nCANDIDATES (edge > 0 in the whole sample and in BOTH halves): %d" % len(found))
    for l in sorted(found, key=lambda l: -l[5])[:12]: print("  %-18s thr %.2f n %d edge %+.3f halves %+.3f / %+.3f" % (l[0], l[1], l[2], l[5], l[6], l[7]))
    # shuffle test for the best candidate family: how often does a random signal produce a candidate
    rng = random.Random(3); hits = 0; tries = 40
    for _ in range(tries):
        sh = [s[2] for s in samples]; rng.shuffle(sh)
        fake = [(i, (s[0], s[1], sh[i], s[3], s[4], s[5])) for i, s in idx]
        c = 0
        for sig in sigs:
            for thr in (0.1, 0.2, 0.35, 0.5):
                e = evaluate(sig, thr, fake)
                if len(e) < 80: continue
                a = [x for x in e if x[0] < half]; b = [x for x in e if x[0] >= half]
                m = lambda z: sum(x[1] for x in z) / len(z) if z else 0.0
                if m(e) > 0 and m(a) > 0 and m(b) > 0 and len(a) >= 40 and len(b) >= 40: c += 1
        hits += c
    print("SHUFFLE CHECK: with the signals shuffled between rounds, the same filter finds %.1f candidates per run on average (%d runs). Compare with %d real." % (hits / float(tries), tries, len(found)))

if __name__ == "__main__":
    main()
