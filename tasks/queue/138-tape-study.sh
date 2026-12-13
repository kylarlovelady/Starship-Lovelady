#!/bin/bash
# QUEUE-OK
# Read-only: tape + candle study in time-boxed chunks (each run caches the days it finishes). Writes memory/inbox/kalshi-tape-study3.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-tape-study3.md
python3 -c "import orjson" 2>/dev/null && O="orjson yes" || O="orjson no"
{ echo "# Kalshi tape + candle study (queue 138, $(date '+%a %d %H:%M'), practice money only, $O)"; echo '```'
  TAPE_BUDGET=170 timeout 270 python3 tape_study.py 14 2>&1 | grep -v "^  read" | head -120
  echo "cached days: $(ls ~/market-data/tape-cache 2>/dev/null | wc -l)"
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT ($(wc -l < "$OUT") lines)"
