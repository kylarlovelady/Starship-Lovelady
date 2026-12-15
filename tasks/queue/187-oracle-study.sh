#!/bin/bash
# QUEUE-OK
# Read-only: oracle (spot vs target, time left, volatility) + point-of-control + scalp-exit study on the last 14 days of recorded ticks. Time-boxed, cached per day, each run continues. Output: memory/inbox/oracle-study-187.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/oracle-study-187.md
{ echo "# Oracle + POC study (queue 187, $(date '+%a %d %H:%M'))"; echo '```'; ORACLE_BUDGET=190 timeout 285 python3 oracle_study.py 14 2>/dev/null | cut -c1-200; echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
