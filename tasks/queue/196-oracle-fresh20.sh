#!/bin/bash
# QUEUE-OK
# Read-only: oracle + point-of-control + scalp study again, now with the FRESH order-book quote (the stored quote was up to 45 s stale), fill delay 20 s. Output memory/inbox/oracle-fresh20.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/oracle-fresh20.md
{ echo "# Oracle study, fresh quotes, delay 20 s ($(date '+%a %d %H:%M'))"; echo '```'; ORACLE_DELAY=20 ORACLE_BUDGET=240 timeout 290 python3 oracle_study.py 14 2>/dev/null | cut -c1-190 | head -75; echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
