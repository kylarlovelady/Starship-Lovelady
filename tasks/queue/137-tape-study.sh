#!/bin/bash
# QUEUE-OK
# Read-only: run the tape + candle study on the recorded history (Coinbase flow, liquidations, OI, candles; the new merged tape appears as it records). Writes memory/inbox/kalshi-tape-study2.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-tape-study2.md
{ echo "# Kalshi tape + candle study (queue 137, $(date '+%a %d %H:%M'), practice money only)"; echo '```'
  ls ~/market-data/ticks-* 2>/dev/null | wc -l | sed 's/^/tick files: /'
  du -ch ~/market-data/ticks-* 2>/dev/null | tail -1
  timeout 270 python3 tape_study.py 14 2>&1 | grep -v "^  read" | head -120; echo "cached days: $(ls ~/market-data/tape-cache 2>/dev/null | wc -l)"
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT ($(wc -l < "$OUT") lines)"
