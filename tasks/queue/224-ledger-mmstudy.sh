#!/bin/bash
# QUEUE-OK
# Ledger two-sided market-making study (read-only): reads ~/market-data/book1s.jsonl only, prints a table.
cd ~/starship/markets 2>/dev/null || exit 1
ls -la ~/market-data/book1s.jsonl 2>&1 | cut -c1-160
wc -l ~/market-data/book1s.jsonl
python3 mm_study.py 2>&1 | head -20
