#!/bin/bash
# QUEUE-OK
# Read-only: why is the Kalshi quote often out of sync at the start of a round (only about 41 of 96 rounds logged)? Writes memory/inbox/kalshi-sync.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-sync.md
{ echo "# Kalshi sync (queue 144, $(date '+%a %d %H:%M'))"; echo '```'
  echo "--- tail kalshi_sync.log"; tail -n 25 ~/market-data/kalshi_sync.log 2>&1 | cut -c1-220
  echo "--- error words in that log (last 2000 lines):"; tail -n 2000 ~/market-data/kalshi_sync.log 2>/dev/null | grep -o -i -E "429|timeout|timed out|403|500|502|503|unauthorized|expired|not found|no market|stale|out of sync" | sort | uniq -c | sort -rn | head
  echo "--- how fresh is the Kalshi part of the ticks (k.t / ks) over the last 400 rows"
  python3 - <<'PY'
import json, glob, os, time, collections
D = os.path.expanduser("~/market-data")
fs = sorted(glob.glob(D + "/ticks-*.jsonl"))
with open(fs[-1], "rb") as fh:
    fh.seek(0, 2); sz = fh.tell(); fh.seek(max(0, sz - 2500000)); lines = fh.read().decode("utf-8", "replace").splitlines()
tot = nok = 0; keys = None; hours = collections.Counter(); hok = collections.Counter()
for ln in lines[1:]:
    try: r = json.loads(ln)
    except ValueError: continue
    k = r.get("k") or {}
    tot += 1; ok = bool(k.get("ticker") and (k.get("yes_ask") is not None or k.get("yes_ask_dollars")))
    nok += ok
    h = time.strftime("%H", time.localtime(r["t"])); hours[h] += 1; hok[h] += ok
    keys = keys or sorted(k.keys())
print("ticks read %d, with a usable Kalshi quote %d (%.0f%%). k keys: %s" % (tot, nok, 100.0 * nok / max(1, tot), keys))
print("by hour (server clock): " + ", ".join("%s:%.0f%%" % (h, 100.0 * hok[h] / hours[h]) for h in sorted(hours)))
PY
  echo '--- sync-related lines in collector.py:'; grep -n "kalshi_t\|def kalshi_poll\|def fetch_kalshi\|KALSHI_EVERY\|sync_loop" collector.py | head -12 | cut -c1-170
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
