#!/bin/bash
# QUEUE-OK
# Kalshi: (1) time-of-day study on all practice history (read-only) -> memory/inbox/kalshi-time-of-day.md  (2) move the old 40 auto experiments aside (renamed, not deleted) so the innovator starts a fresh board of 12.
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-time-of-day.md
{ echo "# Kalshi time-of-day study (queue 134, $(date '+%a %d %H:%M'), practice money only)"; echo '```'
  timeout 280 python3 time_slots.py 2>&1 | head -170
  echo '```'; } > "$OUT" 2>&1
VP=~/market-data/variants.json
if [ -f "$VP" ] && [ ! -f ~/market-data/variants-retired-2026-11-28.json ]; then mv "$VP" ~/market-data/variants-retired-2026-11-28.json && echo "old experiments moved aside" >> "$OUT"; fi
echo "wrote $OUT ($(wc -l < "$OUT") lines)"
