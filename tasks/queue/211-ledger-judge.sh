#!/bin/bash
# QUEUE-OK
# Ledger judge run (read-only, practice money): live ladder wallets since the 04:52 window change, plus practice leaderboard top and bottom. Prints to queue-results.
echo "== live ladder wallets (collector /ladder) =="
curl -s -m 8 http://127.0.0.1:8097/ladder | python3 -c "
import sys,json
d=json.load(sys.stdin)
for k,v in d['summary'].items():
    print(k,'rounds',v['rounds'],'wins',v['wins'],'profit',round(v['profit'],2),'invested',round(v['invested'],2),'roi',v['roi'],'bal',v['bal'])
" 2>&1 | cut -c1-200
echo "== practice leaderboard (head) =="
cd ~/starship/markets || exit 1
timeout 240 python3 leaderboard.py 2>&1 | head -25 | cut -c1-170
echo "== book1s recorder size =="
ls -la ~/market-data/book1s.jsonl 2>&1 | cut -c1-120
wc -l ~/market-data/book1s.jsonl 2>&1
