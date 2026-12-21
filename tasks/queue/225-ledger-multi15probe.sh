#!/bin/bash
# QUEUE-OK
# Ledger run 15 (read-only, public Kalshi API, no keys, no orders): records every 15-minute market (crypto, gold, silver, platinum, palladium, oil) for 200 s into ~/market-data/multi15.jsonl, then prints which series exist and a first lead-lag table. Ends by itself.
cd ~/starship/markets 2>/dev/null || exit 1
timeout 230 python3 multi15_recorder.py --secs 200 --every 3 2>&1 | tail -3
ls -la ~/market-data/multi15.jsonl 2>&1 | cut -c1-160
python3 - <<'PY' 2>&1 | head -20
import json, os, collections
c = collections.Counter(); last = {}
for l in open(os.path.expanduser("~/market-data/multi15.jsonl")):
    try: x = json.loads(l)
    except Exception: continue
    c[x["s"]] += 1; last[x["s"]] = (x.get("bid"), x.get("ask"), x.get("bs"), x.get("as"))
for s in sorted(c): print(s, "rows", c[s], "last bid/ask/bidsize/asksize", last[s])
PY
python3 multi15_leadlag.py 2>&1 | cut -c1-170 | head -16
