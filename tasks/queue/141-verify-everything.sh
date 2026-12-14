#!/bin/bash
# QUEUE-OK
# Read-only full check of the Kalshi agent after the 12-13 fixes: deployed version, restart time, errors, new data feeds present, new wallets trading, and which rounds are missing from the log. Writes memory/inbox/kalshi-verify.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-verify.md
{ echo "# Kalshi verify (queue 141, $(date '+%a %d %H:%M'))"; echo '```'
  echo "repo head on the Pi: $(cd ~/starship && git log --oneline | head -1)"
  echo "marker: $(sed -n 2p collector.py | cut -c1-90)"
  echo "collector processes:"; ps -eo pid,lstart,cmd | grep -E "collector|recorder|supervisor" | grep -v grep | cut -c1-140
  echo "--- service log, errors in last 300 lines:"
  (journalctl -u market-agent -n 300 --no-pager 2>&1 | grep -i -E "error|traceback|failed|exception" | tail -n 8 | cut -c1-200) || true
  ls ~/market-data/*.log 2>/dev/null | head -5
  for f in ~/market-data/collector.log ~/market-data/agent.log ~/market-data/market-agent.log; do [ -f "$f" ] && { echo "--- tail $f"; grep -i -E "error|traceback" "$f" | tail -n 6 | cut -c1-200; }; done
  python3 - <<'PY'
import json, os, time, glob, collections, gzip
D = os.path.expanduser("~/market-data")
now = time.time()
fs = sorted(glob.glob(D + "/ticks-*.jsonl"))
last = None
if fs:
    with open(fs[-1], "rb") as fh:
        fh.seek(0, 2); sz = fh.tell(); fh.seek(max(0, sz - 60000)); lines = fh.read().decode("utf-8", "replace").splitlines()
    for ln in reversed(lines):
        try: last = json.loads(ln); break
        except ValueError: continue
if last:
    print("--- newest tick row: %.0f s old" % (now - last.get("t", 0)))
    print("keys:", sorted(last.keys()))
    print("tape exchanges:", sorted((last.get("tape") or {}).keys()), "| liq2:", last.get("liq2"), "| oi2:", last.get("oi2"), "| lsr:", last.get("lsr"))
# which tape exchanges appeared in the last 200 rows
if fs:
    cnt = collections.Counter(); n = 0; okx = 0
    for ln in lines[-200:]:
        try: r = json.loads(ln)
        except ValueError: continue
        n += 1
        for ex in (r.get("tape") or {}): cnt[ex] += 1
        if r.get("liq2"): okx += 1
    print("last %d rows, rows containing each tape exchange: %s; rows with liq2: %d" % (n, dict(cnt), okx))
# new wallets since the restart (look at last 120000 trade rows)
want = ("v_mult25_raw", "v_engulf100", "v_mom3_100", "v_hold_s100_nyam", "v_hold_s100_nypm", "v_hold_s100_wkend", "v_hold_s100_london", "v_mult25")
cnt = collections.Counter(); lastt = {}
for l in os.popen("tail -n 120000 %s/trades.jsonl" % D):
    try: r = json.loads(l)
    except ValueError: continue
    s = r.get("s")
    if s in want:
        cnt[(s, r.get("a"))] += 1; lastt[s] = r["t"]
print("--- wallet rows (BUY/SELL/SKIP) in the last 120000 rows:")
for k in sorted(cnt): print(" ", k, cnt[k])
for s, t in sorted(lastt.items()): print("  last row for %s: %.0f min ago" % (s, (now - t) / 60))
# rounds logged per hour, last 24h
ts = []
try:
    for l in os.popen("tail -n 400 %s/history/rounds.jsonl" % D):
        try: r = json.loads(l)
        except ValueError: continue
        t = r.get("t") or r.get("start") or r.get("close_t")
        if t and now - t < 86400: ts.append(t)
    h = collections.Counter(time.strftime("%a %H", time.localtime(t - 6 * 3600 + (time.timezone))) for t in ts)
    print("--- rounds in history/rounds.jsonl last 24h: %d (96 expected). Per hour:" % len(ts), dict(sorted(h.items())[-24:]))
except Exception as e: print("rounds check failed:", e)
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
