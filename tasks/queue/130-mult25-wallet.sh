#!/bin/bash
# QUEUE-OK
# Read-only: how v_mult25 (Kylar's strategy) and v_take25_flip are doing on practice money. Writes memory/inbox/kalshi-mult25-wallet.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-mult25-wallet.md
{ echo "# v_mult25 wallet check (queue 130, $(date '+%a %d %H:%M'))"; echo '```'
  timeout 250 python3 - <<'PY'
import leaderboard as L, time
res, ev, n = L.load()
for s in ("v_mult25", "v_take25_flip", "v_take25", "hold"):
    d = ev.get(s, {}); rr = []
    for tk, rs in d.items():
        if tk in res:
            x = L.round_pnl(rs, res[tk])
            if x: rr.append(x)
    rr.sort(key=lambda x: x["t"])
    if not rr: print(s, "no settled rounds yet"); continue
    cut = time.time() - 86400
    v = [x["pnl"] for x in rr]; w = [x["pnl"] for x in rr if x["t"] >= cut]
    sold = sum(1 for tk, rs in d.items() if any(r["a"] == "SELL" for r in rs))
    print("%-14s rounds %4d  profit %+9.2f  win %3.0f%%  avg/rnd %+7.2f  worst drop %.0f  last24h: %d rounds %+.0f  rounds with a sell: %d" % (s, len(v), sum(v), 100.0*sum(1 for x in v if x>0)/len(v), sum(v)/len(v), L.drop(v), len(w), sum(w), sold))
    if s == "v_mult25": print("  first bets:", L.hm(rr[0]["t"]), " last:", L.hm(rr[-1]["t"]), " avg stake %.0f" % (sum(x["stake"] for x in rr)/len(rr)))
PY
  python3 -c "
import json; d=json.load(open('$HOME/market-data/run.json')); print('run.json', {k: d.get(k) for k in ('active','live','strategy','start')})"
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
