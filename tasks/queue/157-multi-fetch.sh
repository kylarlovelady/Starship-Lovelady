#!/bin/bash
# QUEUE-OK
# Read-only: download Kalshi's public price history (settled rounds + minute candles) of the 15-minute gold, oil, metals, currency, rates and index markets into ~/market-data/history/m15 (time-boxed; each run continues where the last stopped). Log: memory/inbox/multi-fetch.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/multi-fetch.md
{ echo "## fetch run 157 ($(date '+%a %d %H:%M'))"; timeout 280 python3 multi_backtest.py fetch 230 7 2>&1 | tail -n 22; echo "cached rounds so far: $(cat ~/market-data/history/m15/*.jsonl 2>/dev/null | wc -l)"; } >> "$OUT" 2>&1
echo "ok 157"
