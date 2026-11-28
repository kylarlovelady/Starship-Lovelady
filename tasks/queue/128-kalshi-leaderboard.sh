#!/bin/bash
# QUEUE-OK
# Kalshi cleanup step 1 (read-only, practice money): rank every strategy, flip test, where losers lose, and the list of variants defined in sim.py. Writes memory/inbox/kalshi-leaderboard.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-leaderboard.md
{ echo "# Kalshi leaderboard + flip test (queue 128, $(date '+%a %d %H:%M'), practice money only)"; echo; echo '```'
  echo "trades.jsonl size: $(du -h ~/market-data/trades.jsonl 2>/dev/null | cut -f1)"
  timeout 280 python3 leaderboard.py 2>&1 | head -150
  echo; echo "---- variants defined in sim.py ----"
  python3 -c "import sim; print(len(sim.VARIANTS), 'variants'); print(' '.join(sorted(sim.VARIANTS)))" 2>&1 | fold -w 160
  echo; echo "---- live flags ----"; python3 -c "
import json; d=json.load(open('$HOME/market-data/run.json')); print({k: d.get(k) for k in ('active','live','strategy','start')})" 2>&1 | head -3
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT ($(wc -l < "$OUT") lines)"
