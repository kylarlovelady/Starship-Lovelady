#!/bin/bash
# QUEUE-OK
# Ledger judge run 5 (read-only, practice money): ladder wallets from ladder.json, then the four new crowd wallets (v_prev100, v_prev45_100, v_mom15_100, v_consensus100) plus v_mom3_100 from the full leaderboard, and the recorder size.
echo "== ladder wallets from ladder.json =="
cd ~/starship/markets || exit 1
python3 - <<'PY' 2>&1 | cut -c1-220
import json, os, ladder
p = os.path.join(os.path.expanduser("~"), "market-data", "ladder.json")
print("file:", os.path.exists(p), "age_min:", round((__import__("time").time()-os.path.getmtime(p))/60,1) if os.path.exists(p) else None)
st = ladder.load_state(p)
for k, v in ladder.summary(st).items():
    print(k, "rounds", v["rounds"], "wins", v["wins"], "profit", round(v["profit"],2), "invested", round(v["invested"],2), "roi", v["roi"], "open", v["open"])
PY
echo "== crowd wallets from the full leaderboard (header, then the five we judge) =="
timeout 240 python3 leaderboard.py 2>&1 | grep -E "strategy  |v_prev100|v_prev45_100|v_mom15_100|v_consensus100|v_mom3_100|v_engulf100|lad_" | head -20 | cut -c1-170
echo "== book1s recorder size =="
ls -la ~/market-data/book1s.jsonl 2>&1 | cut -c1-120
wc -l ~/market-data/book1s.jsonl 2>&1
