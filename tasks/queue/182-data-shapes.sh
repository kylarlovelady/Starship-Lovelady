#!/bin/bash
# QUEUE-OK
# Read-only: shapes of the Kalshi data files (first rows, trimmed) so the "oracle" study (spot vs target, time left, volatility -> chance of UP, compared with Kalshi's price) can be written.
OUT=~/starship/memory/inbox/data-shapes.md
D=~/market-data
{ echo "# data shapes ($(date '+%a %d %H:%M'))"
for f in history/rounds.jsonl history/candles.jsonl calls.jsonl; do echo "## $f: $(wc -l < $D/$f) rows"; head -c 700 $D/$f | head -2 | cut -c1-600; tail -1 $D/$f | cut -c1-500; done
echo "## ticks (latest day) first and 3000th row"; T=$(ls $D/ticks-*.jsonl | tail -2 | head -1); echo $T; head -1 $T | cut -c1-900; sed -n 3000p $T | cut -c1-900
echo "## trades.jsonl last row"; tail -1 $D/trades.jsonl | cut -c1-500
} > "$OUT" 2>&1
echo done
