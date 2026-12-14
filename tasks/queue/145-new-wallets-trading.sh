#!/bin/bash
# QUEUE-OK
# Read-only: are the fixed wallets (v_mult25_raw, v_engulf100, v_mom3_100) placing bets since the 19:48 restart? Shows each wallet's rows and the newest 'why'. Writes memory/inbox/kalshi-wallets-now.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-wallets-now.md
{ echo "# New wallets now (queue 145, $(date '+%a %d %H:%M'))"; echo '```'
  python3 - <<'PY'
import json, os, time, collections
D = os.path.expanduser("~/market-data"); now = time.time()
want = ("v_mult25_raw", "v_engulf100", "v_mom3_100", "v_hold_s100_wkend", "v_hold_s100_nyam", "v_take25", "hold")
cnt = collections.Counter(); last = {}; since = now - 1500
for l in os.popen("tail -n 40000 %s/trades.jsonl" % D):
    try: r = json.loads(l)
    except ValueError: continue
    s = r.get("s")
    if s in want and r.get("t", 0) >= since:
        cnt[(s, r.get("a"))] += 1; last[s] = r
print("rows in the last 25 minutes:")
for k in sorted(cnt): print(" ", k, cnt[k])
for s, r in sorted(last.items()): print(" ", s, "newest:", r.get("a"), r.get("side"), "px", r.get("px"), "$", r.get("d"), "|", (r.get("why") or "")[:150])
if not cnt: print("  none")
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
