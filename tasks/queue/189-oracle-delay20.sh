#!/bin/bash
# QUEUE-OK
# Read-only: same oracle study but we only get filled 20 seconds AFTER the signal (tests whether the big "edge" was just a stale Kalshi quote). Output memory/inbox/oracle-delay20.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/oracle-delay20.md
{ echo "# Oracle study with 20 s fill delay ($(date '+%a %d %H:%M'))"; echo '```'; ORACLE_DELAY=20 ORACLE_BUDGET=100 timeout 280 python3 oracle_study.py 14 2>/dev/null | cut -c1-190 | grep -E "ORACLE|oracle>0.1|oracle>0.06|CANDIDATES|SHUFFLE|rule " | head -26; echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
