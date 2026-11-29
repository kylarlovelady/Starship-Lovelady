#!/bin/bash
# QUEUE-OK
# Read-only: compare Kylar's strategy family on practice money, and count how many rounds each one traded since 07:16 (why so few?). Writes memory/inbox/kalshi-mult-family2.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-mult-family2.md
{ echo "# Kylar strategy family (fresh) (queue 132, $(date '+%a %d %H:%M'))"; echo '```'
  timeout 250 python3 - <<'PY'
import leaderboard as L, time
res, ev, n = L.load()
t0 = time.time() - 86400
allr = set(tk for d in ev.values() for tk in d)
print("distinct rounds with any practice trade:", len(allr))
for s in ("v_mult25", "v_mult25_stop40", "v_mult40", "v_mult40_stop40", "v_take25", "v_take25_flip"):
    d = ev.get(s, {}); rr = []
    for tk, rs in d.items():
        x = L.round_pnl(rs, res[tk]) if tk in res else None
        if x and x["t"] >= t0: rr.append(x)
    open_ = len(d)
    if not rr: print("%-16s rounds traded %d, settled in 24h: 0" % (s, open_)); continue
    v = [x["pnl"] for x in rr]
    print("%-16s rounds traded %4d  settled(24h) %4d  profit %+9.2f  win %3.0f%%  avg/rnd %+7.2f" % (s, open_, len(rr), sum(v), 100.0*sum(1 for x in v if x>0)/len(v), sum(v)/len(v)))
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
