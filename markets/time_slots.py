#!/usr/bin/env python3
"""TIME-OF-DAY STUDY (read-only, practice money, fees included).
Does any strategy do better in certain sessions (weekday/weekend x Asia-overnight / London / NY open / NY afternoon / evening, New York clock)?
1) average result of ALL strategies per session (is the market itself easier at some times?)
2) per hour of day for the plain 'hold' strategy
3) per strategy x session: profit, return per dollar staked, first half vs second half of history. A candidate needs enough rounds and BOTH halves positive.
4) CHANCE CHECK: shuffle the session labels 100 times; how many 'candidates' appear by luck alone. Only a real count well above that is worth a forward test.
   python3 time_slots.py"""
import os, sys, random, time
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leaderboard as L
NY = ZoneInfo("America/New_York")
SESS = ["Asia/overnight 20-03", "London 03-09:30", "NY open 9:30-12", "NY afternoon 12-16", "Evening 16-20"]
def slot(t):
    d = datetime.fromtimestamp(t, NY); h = d.hour + d.minute / 60.0
    s = 0 if (h >= 20 or h < 3) else 1 if h < 9.5 else 2 if h < 12 else 3 if h < 16 else 4
    if h < 3: d = d.replace(day=d.day)   # late-night rounds count with the previous evening's day type
    wk = d.weekday()
    if h < 3: wk = (wk - 1) % 7
    return ("Wkday" if wk < 5 else "Wkend", s)
def main():
    res, ev, n = L.load()
    data = {}
    for s, d in ev.items():
        rr = []
        for tk, rs in d.items():
            if tk in res:
                x = L.round_pnl(rs, res[tk])
                if x and x["stake"] > 0: rr.append(x)
        rr.sort(key=lambda x: x["t"])
        if len(rr) >= 100: data[s] = rr
    print("TIME-OF-DAY STUDY (practice money, after fees, New York clock). %d strategies with 100+ rounds." % len(data))
    # 1) all strategies per session, return per dollar
    agg = defaultdict(lambda: [0, 0.0, 0.0])
    for s, rr in data.items():
        for x in rr:
            a = agg[slot(x["t"])]; a[0] += 1; a[1] += x["pnl"]; a[2] += x["stake"]
    print("\n1) ALL strategies together, return per dollar staked by session (negative = the fee-and-coinflip drag; compare sessions to each other)")
    print("  %-8s %-22s %8s %10s %8s" % ("days", "session", "bets", "profit", "ret%"))
    for dt in ("Wkday", "Wkend"):
        for i, nm in enumerate(SESS):
            a = agg[(dt, i)]
            if a[0]: print("  %-8s %-22s %8d %+10.0f %+7.1f%%" % (dt, nm, a[0], a[1], 100 * a[1] / max(1, a[2])))
    # 2) per ET hour for hold
    base = data.get("hold") or data.get("v_hold") or next(iter(data.values()))
    hr = defaultdict(lambda: [0, 0.0, 0.0, 0])
    for x in base:
        h = datetime.fromtimestamp(x["t"], NY).hour; a = hr[h]; a[0] += 1; a[1] += x["pnl"]; a[2] += x["stake"]; a[3] += 1 if x["pnl"] > 0 else 0
    print("\n2) PLAIN HOLD strategy by New York hour (rounds, profit, return per dollar, win%)")
    for h in range(24):
        a = hr[h]
        if a[0]: print("  %02d:00  %5d %+8.0f %+7.1f%% %4.0f%%" % (h, a[0], a[1], 100 * a[1] / max(1, a[2]), 100.0 * a[3] / a[0]))
    # 3) strategy x session
    MINN, MINRET = 60, 0.03
    def cands(rr, labels):
        half = len(rr) // 2; b = defaultdict(lambda: [0, 0.0, 0.0, 0.0, 0.0, 0.0])
        for i, (x, lab) in enumerate(zip(rr, labels)):
            z = b[lab]; z[0] += 1; z[1] += x["pnl"]; z[2] += x["stake"]
            if i < half: z[3] += x["pnl"]; z[4] += x["stake"]
            else: z[5] += x["pnl"]
        return b
    def ok(z):
        # both halves positive, total return >= MINRET, enough rounds
        return z[0] >= MINN and z[1] / max(1, z[2]) >= MINRET and z[3] > 0 and z[5] > 0
    real = []; table = []
    for s, rr in sorted(data.items()):
        b = cands(rr, [slot(x["t"]) for x in rr])
        for lab, z in b.items():
            table.append((100 * z[1] / max(1, z[2]), s, lab, z))
            if ok(z): real.append((100 * z[1] / max(1, z[2]), s, lab, z))
    print("\n3) CANDIDATES: strategy x session with >= %d rounds, return >= +%.0f%% per dollar, and BOTH halves of history positive" % (MINN, 100 * MINRET))
    print("  %-22s %-6s %-22s %6s %9s %7s %9s %9s" % ("strategy", "days", "session", "rounds", "profit", "ret%", "1st half", "2nd half"))
    for r, s, lab, z in sorted(real, reverse=True)[:40]:
        print("  %-22s %-6s %-22s %6d %+9.0f %+6.1f%% %+9.0f %+9.0f" % (s[:22], lab[0], SESS[lab[1]], z[0], z[1], r, z[3], z[5]))
    print("  %d candidates found." % len(real))
    # 4) chance check
    rng = random.Random(7); counts = []
    for _ in range(100):
        c = 0
        for s, rr in data.items():
            labs = [slot(x["t"]) for x in rr]; rng.shuffle(labs)
            c += sum(1 for z in cands(rr, labs).values() if ok(z))
        counts.append(c)
    counts.sort()
    print("\n4) CHANCE CHECK: with session labels shuffled, the same filter finds %d candidates on average (range %d to %d, 95th percentile %d)." % (sum(counts) / len(counts), counts[0], counts[-1], counts[94]))
    print("   Real count %d. If it is not clearly above the 95th percentile, these are luck and not a time-of-day edge." % len(real))
    print("\n5) BEST AND WORST single cells by return (any rounds >= %d), for reference" % MINN)
    t2 = sorted([t for t in table if t[3][0] >= MINN], key=lambda t: -t[0])
    for r, s, lab, z in t2[:8] + t2[-8:]:
        print("  %-22s %-6s %-22s %6d %+9.0f %+6.1f%%  halves %+.0f / %+.0f" % (s[:22], lab[0], SESS[lab[1]], z[0], z[1], r, z[3], z[5]))
if __name__ == "__main__":
    main()
