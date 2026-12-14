#!/bin/bash
# QUEUE-OK
# Read-only: why have the candle and time-of-day wallets traded so rarely, and is the innovator making experiments? Writes memory/inbox/kalshi-diagnose.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-diagnose.md
{ echo "# Kalshi diagnose (queue 140, $(date '+%a %d %H:%M'))"; echo '```'
  echo "collector marker: $(sed -n 2p collector.py | cut -c1-120)"
  echo "agent started: $(systemctl show market-agent -p ActiveEnterTimestamp 2>/dev/null)"
  ls -la ~/market-data/variants*.json 2>&1 | cut -c1-150
  python3 - <<'PY'
import json, os, collections
D = os.path.expanduser("~/market-data")
try:
    v = json.load(open(D + "/variants.json")); print("innovator experiments now:", len(v), sorted(v)[:12])
except Exception as e: print("variants.json:", e)
cnt = collections.Counter(); last = {}
want = ("v_engulf100", "v_mom3_100", "v_hold_s100_nyam", "v_hold_s100_nypm", "v_hold_s100_wkend", "v_hold_s100_london")
for l in os.popen("tail -n 300000 %s/trades.jsonl" % D):
    try: r = json.loads(l)
    except ValueError: continue
    s = r.get("s")
    if s in want or (s or "").startswith("v_x"):
        cnt[(s, r.get("a"))] += 1; last[s] = r
for k in sorted(cnt): print(k, cnt[k])
for s, r in sorted(last.items()): print(s, "LAST:", r.get("a"), r.get("side"), (r.get("why") or "")[:170])
PY
  for f in ~/market-data/innovate*.log ~/market-data/innovator*.json; do [ -f "$f" ] && { echo "--- $f"; tail -n 6 "$f" | cut -c1-200; }; done
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
