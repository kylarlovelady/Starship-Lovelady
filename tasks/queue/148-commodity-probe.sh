#!/bin/bash
# QUEUE-OK
# Read-only: find Kalshi's 15-minute gold, silver and oil markets and how active they are. Writes memory/inbox/commodity-probe2.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/commodity-probe2.md
{ echo "# Commodity 15-minute probe (queue 148, $(date '+%a %d %H:%M'))"; echo '```'
  timeout 250 python3 commodity_probe.py 2>&1 | cut -c1-260 | head -150
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
