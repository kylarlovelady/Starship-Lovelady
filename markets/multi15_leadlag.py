#!/usr/bin/env python3
"""READ-ONLY lead-lag test across Kalshi 15-minute markets (Ledger, 2026-12-21). Reads ~/market-data/multi15.jsonl (see multi15_recorder.py).
Question: when the BTC 15-minute market's price moves, does another market (ETH, gold, oil ...) move before it or after it?
Method: per ticker, mid = (bid+ask)/2 in cents, put on a 5-second grid (last value in each bin), take the change from the previous bin ONLY within the same
round (same ticker). Then for each series versus BTC, correlate BTC change at bin i with the other series' change at bin i+k, k = -3..+3 bins (-15 s to +15 s).
k > 0 means BTC moved first and the other followed; k < 0 means the other moved first. z = r * sqrt(n); |z| under 3 is noise (many lags are tested, so 3, not 2).
No trading, no money. Needs hours of data across rounds to mean anything. Run: python3 multi15_leadlag.py [file] [ref_series=KXBTC15M]"""
import collections, json, math, os, sys

F = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/market-data/multi15.jsonl")
REF = sys.argv[2] if len(sys.argv) > 2 else "KXBTC15M"
BIN, LAGS = 5, range(-3, 4)


def load(path):
    last = {}                                  # (series, ticker, bin) -> mid
    for line in open(path):
        try:
            x = json.loads(line)
        except Exception:
            continue
        if x.get("bid") is None or x.get("ask") is None:
            continue
        last[(x["s"], x["tk"], int(x["t"] // BIN))] = (x["bid"] + x["ask"]) / 2.0
    return last


def deltas(last):
    """(series, bin) -> sum of 5 s mid changes inside one ticker (a series has one open round at a time, so one value per bin)."""
    by = collections.defaultdict(dict)
    for (s, tk, b), v in last.items():
        by[(s, tk)][b] = v
    out = collections.defaultdict(dict)
    for (s, tk), d in by.items():
        for b in sorted(d):
            if b - 1 in d:
                out[s][b] = d[b] - d[b - 1]
    return out


def corr(xs, ys):
    n = len(xs)
    if n < 30:
        return None, n
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs)); sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx == 0 or sy == 0:
        return None, n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy), n


def main():
    if not os.path.exists(F):
        print("no file", F); return
    d = deltas(load(F))
    if REF not in d:
        print("reference series %s has no 5 s changes yet; series seen: %s" % (REF, ", ".join(sorted(d)) or "none")); return
    print("lead-lag vs %s, %d s bins. k>0: %s moved first, the other followed. k<0: the other moved first. cell = r (z)" % (REF, BIN, REF))
    print("%-14s %6s " % ("series", "bins") + " ".join("k=%+d" % k + " " * 8 for k in LAGS))
    for s in sorted(d):
        if s == REF:
            continue
        cells, nmax = [], 0
        for k in LAGS:
            xs, ys = [], []
            for b, v in d[REF].items():
                w = d[s].get(b + k)
                if w is not None:
                    xs.append(v); ys.append(w)
            r, n = corr(xs, ys); nmax = max(nmax, n)
            cells.append("%+.2f(%+.1f)" % (r, r * math.sqrt(n)) if r is not None else "   n/a    ")
        print("%-14s %6d " % (s, nmax) + " ".join(c.ljust(12) for c in cells))
    print("Noise rule: |z| < 3 is noise. A real lead needs the SAME sign and size on a second, later day before anyone bets on it.")


if __name__ == "__main__":
    main()
