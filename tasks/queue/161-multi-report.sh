#!/bin/bash
# QUEUE-OK
# Read-only: run every strategy idea on every cached 15-minute market and report what (if anything) beats fees, by market and by time of day. Writes memory/inbox/multi-backtest-volume.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/multi-backtest-volume.md
{ echo "# Multi-market backtest (queue 161 (with volume signals), $(date '+%a %d %H:%M'), practice only)"; echo '```'
  timeout 270 python3 multi_backtest.py report 2>&1 | cut -c1-200 | head -170
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
