"""Replay Kylar's ladder on recorded rounds (ticks-*.jsonl in ~/market-data). Run on the Pi: python3 ladder_backtest.py
Caveat: the ticks hold Kalshi's market-list quotes, which can lag the live book by 10-20 cents in fast moves,
so this is a rough test. The live practice wallets (real book) are the real test."""
import glob, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ladder, calendar, time
D = os.path.expanduser("~/market-data")
res = {}
try:
    for line in open(os.path.join(D, "history", "rounds.jsonl")):
        x = json.loads(line); res[x["ticker"]] = x.get("result")
except Exception as e:
    print("no rounds.jsonl", e)
rounds = {}
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for f in sorted(glob.glob(os.path.join(D, "ticks-*.jsonl*")))[-DAYS:]:
    print("reading", os.path.basename(f), flush=True)
    for line in (gzip.open(f, "rt") if f.endswith(".gz") else open(f)):
        try:
            x = json.loads(line); k = x.get("k") or {}
            tk = k.get("ticker"); b = k.get("yes_bid_dollars"); a = k.get("yes_ask_dollars"); ct = k.get("close_time")
            if not (tk and b and a and ct):
                continue
            if rounds.get(tk) and x["t"] - rounds[tk][1][-1][0] < 1.0:
                continue                                 # one quote per second is plenty
            ce = calendar.timegm(time.strptime(ct[:19], "%Y-%m-%dT%H:%M:%S"))
            rounds.setdefault(tk, [ce, []])[1].append((x["t"], float(b) * 100, float(a) * 100))
        except Exception:
            pass
tot = {k: ladder.new_wallet() for k in ladder.VARIANTS}
n = 0
for tk, (ce, ticks) in sorted(rounds.items(), key=lambda kv: kv[1][0]):
    r = res.get(tk)
    if r not in ("UP", "DOWN") or len(ticks) < 300:
        continue
    n += 1
    for name, P in ladder.VARIANTS.items():
        w = tot[name]
        w["bal"] = ladder.START                      # fresh $1000 each round: measures per-round edge, not compounding
        for t, bid, ask in ticks:
            if t > ce:
                break
            ladder.step(w, P, t, tk, ce, bid, ask)
        ladder.settle(w, r, ce)
        w["last_ticker"] = None
print("rounds replayed:", n)
for name, s in ladder.summary(tot).items():
    print("%-16s rounds traded %4d wins %4d profit %9.2f invested %9.2f ROI %s%%" % (name, s["rounds"], s["wins"], s["profit"], s["invested"], s["roi"]))
