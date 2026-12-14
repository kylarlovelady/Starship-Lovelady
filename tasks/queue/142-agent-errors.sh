#!/bin/bash
# QUEUE-OK
# Read-only: is the market agent erroring? Shows the error field of the newest tick, service status, and the tails of the agent logs. Writes memory/inbox/kalshi-errors.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-errors.md
{ echo "# Kalshi errors (queue 142, $(date '+%a %d %H:%M'))"; echo '```'
  python3 - <<'PY'
import json, glob, os, collections
D = os.path.expanduser("~/market-data")
fs = sorted(glob.glob(D + "/ticks-*.jsonl"))
with open(fs[-1], "rb") as fh:
    fh.seek(0, 2); sz = fh.tell(); fh.seek(max(0, sz - 400000)); lines = fh.read().decode("utf-8", "replace").splitlines()
errs = collections.Counter(); xs = {}
for ln in lines[-300:]:
    try: r = json.loads(ln)
    except ValueError: continue
    e = r.get("err")
    if e: errs[json.dumps(e)[:260]] += 1
    if r.get("x"): xs = r["x"]
print("tick err field, last 300 rows:", dict(errs.most_common(5)) if errs else "none")
print("x keys:", sorted(xs.keys())[:30] if isinstance(xs, dict) else xs)
PY
  echo "--- systemctl status:"; systemctl status market-agent --no-pager -l 2>&1 | tail -n 25 | cut -c1-220
  for f in supervisor alerts lab; do echo "--- tail $f.log"; tail -n 12 ~/market-data/$f.log 2>&1 | cut -c1-240; done
  echo "--- any traceback in the newest ticks/state files? grep Traceback in logs:"; grep -l -i traceback ~/market-data/*.log 2>/dev/null | head
  ls -la ~/market-data/sim*.json ~/market-data/state*.json ~/market-data/run.json 2>&1 | cut -c1-160
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
