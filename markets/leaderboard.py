#!/usr/bin/env python3
"""LEADERBOARD + FLIP TEST (read-only, practice money, fees included).
1) every practice strategy ranked: all-time, last 14 days, rounds, win rate, worst drop, first vs second half.
2) FLIP TEST: for strategies that only buy and hold to the end, what the opposite bet on the same rounds would have earned
   (same dollars, other side at its ask, fees in), and where the losers lose (by side and entry price) so an opposite rule can be tried on UNSEEN rounds.
   python3 leaderboard.py"""
import json, math, os, sys, time, statistics as st
from collections import defaultdict
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wallet_curve import outcomes, fee_total, hm

def load():
    res = outcomes()
    ev = defaultdict(lambda: defaultdict(list))
    n = 0
    for l in open(os.path.join(D, "trades.jsonl")):
        try: r = json.loads(l)
        except ValueError: continue
        s = r.get("s")
        if not s or r.get("live") or r.get("a") not in ("BUY", "SELL") or not r.get("c") or not r.get("px"): continue
        ev[s][r.get("ticker")].append(r); n += 1
    return res, ev, n

def round_pnl(rs, res_tk, flip=False):
    """P&L of one round from its BUY/SELL rows. flip=True: same dollars on the OTHER side, only valid for buy-and-hold rounds."""
    rs = sorted(rs, key=lambda r: r["t"]); cash = 0.0; stake = 0.0; pos = {"UP": 0, "DOWN": 0}
    for r in rs:
        c, p, sd = int(r["c"]), float(r["px"]), r["side"]
        if flip:
            if r["a"] != "BUY": return None
            ask, bid = r.get("ask"), r.get("bid")                     # Up's ask/bid when the trade was decided (cents or dollars)
            try:
                ask = float(ask); bid = float(bid)
                if ask > 1.5: ask /= 100.0
                if bid > 1.5: bid /= 100.0
                op = (1.0 - bid) if sd == "UP" else ask               # price of the other side
            except (TypeError, ValueError):
                op = 1.0 - p + 0.02
            op = min(0.99, max(0.01, op))
            d = c * p
            c2 = int(d / op + 1e-9)
            if c2 < 1: return None
            sd2 = "DOWN" if sd == "UP" else "UP"
            cash -= c2 * op + fee_total(c2, op); stake += c2 * op; pos[sd2] += c2
        elif r["a"] == "BUY":
            cash -= c * p + fee_total(c, p); stake += c * p; pos[sd] += c
        else:
            c = min(c, pos[sd])
            if c > 0: cash += c * p - fee_total(c, p); pos[sd] -= c
    end = sum(pos[sd] * (1.0 if res_tk == sd else 0.0) for sd in pos)
    return {"t": rs[0]["t"], "pnl": cash + end, "stake": stake, "side": rs[0]["side"], "px": float(rs[0]["px"])}

def drop(vals):
    peak = cur = worst = 0.0
    for v in vals:
        cur += v; peak = max(peak, cur); worst = max(worst, peak - cur)
    return worst

def main():
    res, ev, n = load()
    now = time.time(); cut = now - 14 * 86400
    print("LEADERBOARD (pretend money, after fees). Run %s. %d practice trade rows, %d strategies." % (hm(now), n, len(ev)))
    rows = []
    for s, d in ev.items():
        rr = []
        for tk, rs in d.items():
            if tk not in res: continue
            x = round_pnl(rs, res[tk])
            if x: rr.append(x)
        rr.sort(key=lambda x: x["t"])
        if len(rr) < 20: continue
        v = [x["pnl"] for x in rr]; half = len(v) // 2
        rec = [x["pnl"] for x in rr if x["t"] >= cut]
        rows.append((s, len(v), sum(v), 100.0 * sum(1 for x in v if x > 0) / len(v), sum(v) / len(v), drop(v), sum(v[:half]), sum(v[half:]),
                     len(rec), sum(rec), sum(x["stake"] for x in rr) / len(rr), rr[-1]["t"]))
    rows.sort(key=lambda r: -r[2] / max(1.0, r[10] * r[1]))             # by return per dollar staked, so big and small stakes compare fairly
    print("\nA) RANKED by profit per dollar staked (best first). 'last14' = last 14 days. 'ret' = profit / total staked.")
    print("  %-30s %6s %10s %6s %9s %5s %10s %10s %7s %10s %s" % ("strategy", "rounds", "profit", "win%", "avg/rnd", "ret%", "1st half", "2nd half", "r14", "last14", "last round"))
    for r in rows:
        print("  %-30s %6d %+10.0f %5.0f%% %+9.2f %+4.1f%% %+10.0f %+10.0f %7d %+10.0f %s" % (r[0][:30], r[1], r[2], r[3], r[4], 100.0 * r[2] / max(1.0, r[10] * r[1]), r[6], r[7], r[8], r[9], hm(r[11])))
    print("\nB) FLIP TEST on strategies that only buy and hold (same dollars on the OTHER side, other side at its ask, fees in).")
    print("   flip ret = flipped profit / dollars staked.  A flip is only worth trying if BOTH halves of the history are positive.")
    print("  %-30s %6s %10s %10s %8s %10s %10s" % ("strategy", "rounds", "actual", "flipped", "flip ret", "flip 1st", "flip 2nd"))
    flips = {}
    for s, d in sorted(ev.items()):
        a = []; f = []
        for tk, rs in d.items():
            if tk not in res: continue
            x = round_pnl(rs, res[tk]); y = round_pnl(rs, res[tk], flip=True)
            if x and y: a.append(x); f.append(y)
        if len(f) < 50: continue
        f.sort(key=lambda x: x["t"]); a.sort(key=lambda x: x["t"]); h = len(f) // 2
        flips[s] = (a, f)
        stk = sum(x["stake"] for x in f)
        print("  %-30s %6d %+10.0f %+10.0f %+7.1f%% %+10.0f %+10.0f" % (s[:30], len(f), sum(x["pnl"] for x in a), sum(x["pnl"] for x in f), 100.0 * sum(x["pnl"] for x in f) / max(1.0, stk),
                                                                          sum(x["pnl"] for x in f[:h]), sum(x["pnl"] for x in f[h:])))
    rep = "v_hold_s100" if "v_hold_s100" in flips else (next(iter(flips)) if flips else None)
    if rep:
        a, f = flips[rep]
        print("\nC) WHERE THE LOSERS LOSE (%s, per dollar staked): bet as made vs flipped, by side and entry price." % rep)
        print("  %-22s %6s %9s %9s %9s %9s" % ("bucket", "rounds", "win%", "actual", "ret%", "flip ret%"))
        by = defaultdict(lambda: [0, 0, 0.0, 0.0, 0.0, 0.0])
        for x, y in zip(a, f):
            b = "%s %s" % (x["side"], "0-40c" if x["px"] < 0.40 else "40-60c" if x["px"] < 0.60 else "60-80c" if x["px"] < 0.80 else "80c+")
            z = by[b]; z[0] += 1; z[1] += 1 if x["pnl"] > 0 else 0; z[2] += x["pnl"]; z[3] += x["stake"]; z[4] += y["pnl"]; z[5] += y["stake"]
        for b in sorted(by):
            z = by[b]
            print("  %-22s %6d %8.0f%% %+9.0f %+8.1f%% %+8.1f%%" % (b, z[0], 100.0 * z[1] / z[0], z[2], 100.0 * z[2] / max(1.0, z[3]), 100.0 * z[4] / max(1.0, z[5])))
        print("  (a positive 'flip ret%' with enough rounds is a candidate only; it must then hold on rounds it has NOT seen.)")

if __name__ == "__main__":
    main()
