#!/usr/bin/env python3
"""READ-ONLY two-sided market-making study (Ledger, 2026-12-21). Trades nothing. Reads ~/market-data/book1s.jsonl (one line per finished
15-minute round, h = [[sec, mid_cents, bid, ask], ...] once a second). Question: if we rest a YES bid at the best bid and a NO bid at (100 - best ask)
during minutes 1-10 of a round, one contract each, hold to settlement, do we beat fees?
No trade tape in this file, so fills are modelled two ways and BOTH are printed (truth lies between; NOT CONFIRMED which is closer):
  STRICT: our bid fills only when the opposite side has crossed it (ask <= our YES bid, or bid >= our NO-side price): a sell really hit us.
  TOUCH : fills when the best bid falls below our bid (price traded through our level). Optimistic, ignores queue position.
Outcome (settlement) is read from the last second: mid >= 90 = YES won, mid <= 10 = NO won, else the round is skipped (unknown).
Maker fee 1.75% x p x (1-p), ASSUMED (confirm with one real fill); taker 7% shown for comparison on a buy at the ask. Needs 2+ days of rounds to mean anything:
under 100 filled quotes per mode is noise (|z| < 2). Run: python3 mm_study.py [file]"""
import json, math, os, sys
F = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/market-data/book1s.jsonl")
fm = lambda p: 0.0175 * p * (1 - p)
ft = lambda p: 0.07 * p * (1 - p)


def rounds(path):
    for line in open(path):
        try:
            x = json.loads(line)
        except Exception:
            continue
        h = [r for r in (x.get("h") or []) if len(r) >= 4 and r[2] is not None and r[3] is not None]
        if len(h) > 120:
            yield x, h


def settle(h):
    m = h[-1][1]
    return True if m >= 90 else False if m <= 10 else None


def quote(h, mode, t0=60, t1=600):
    """Return (yes_fill_price, no_fill_price) in dollars or None. Quotes are posted at second t0 and rest until t1 (never re-quoted)."""
    start = h[0][0] + t0
    seg = [r for r in h if start <= r[0] <= h[0][0] + t1]
    if not seg:
        return None, None
    by, ay = seg[0][2], seg[0][3]            # YES bid, YES ask (cents)
    if ay - by < 1:
        return None, None
    nb = 100 - ay                              # our NO bid (buy NO) at the NO-side best bid
    yf = nf = None
    for _, _, b, a in seg[1:]:
        if yf is None and ((a <= by) if mode == "strict" else (b < by)):
            yf = by / 100
        if nf is None and ((b >= ay) if mode == "strict" else (a > ay)):
            nf = nb / 100
        if yf is not None and nf is not None:
            break
    return yf, nf


def main():
    if not os.path.exists(F):
        print("no file", F); return
    for mode in ("strict", "touch"):
        n = fills = wins = 0; pnl = []; both = 0; taker = []
        for x, h in rounds(F):
            res = settle(h)
            if res is None:
                continue
            n += 1
            yf, nf = quote(h, mode)
            got = 0
            for side, p in (("yes", yf), ("no", nf)):
                if p is None:
                    continue
                got += 1; fills += 1
                win = (res if side == "yes" else not res)
                wins += win
                pnl.append((1 - p if win else -p) - fm(p))
            both += got == 2
            ay = h[60][3]
            if ay:
                p = ay / 100; win = res
                taker.append((1 - p if win else -p) - ft(p))
        mean = sum(pnl) / len(pnl) if pnl else 0
        sd = (sum((v - mean) ** 2 for v in pnl) / (len(pnl) - 1)) ** .5 if len(pnl) > 1 else 0
        z = mean / (sd / math.sqrt(len(pnl))) if sd else 0
        print(f"[{mode}] rounds {n}, filled quotes {fills} ({both} rounds filled BOTH sides), win% of fills {100*wins/max(fills,1):.0f}, "
              f"profit per filled contract ${mean:+.4f}, total ${sum(pnl):+.2f}, z {z:+.2f}", "(noise)" if abs(z) < 2 else "")
        if taker:
            print(f"   taker YES at the ask, minute 1, same rounds: ${sum(taker)/len(taker):+.4f} per contract (n {len(taker)})")


main()
