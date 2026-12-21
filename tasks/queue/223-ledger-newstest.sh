#!/bin/bash
# QUEUE-OK
# Ledger news test (read-only): do headlines move Bitcoin before price? Reads ~/market-data only, prints a table.
cd ~/starship/markets 2>/dev/null || cd ~/starship/markets || exit 1
ls -la ~/market-data/news.jsonl ~/market-data/history/btc1m.jsonl 2>&1 | cut -c1-160
wc -l ~/market-data/news.jsonl
python3 news_test.py 2>&1 | head -40
