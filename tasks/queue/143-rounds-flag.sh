#!/bin/bash
# QUEUE-OK
# Read-only: why do only about 41 of 96 rounds get settled by Kalshi in time? For the last rounds that fell back to an estimate, ask Kalshi's public API for the real result now, how long after close it was posted, and whether the estimate was right. Writes memory/inbox/kalshi-rounds-flag.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-rounds-flag.md
{ echo "# Rounds flag (queue 143, $(date '+%a %d %H:%M'))"; echo '```'
  timeout 240 python3 - <<'PY'
import json, os, time, urllib.request, collections
D = os.path.expanduser("~/market-data")
rows = []
for l in os.popen("tail -n 400 %s/calls.jsonl" % D):
    try: rows.append(json.loads(l))
    except ValueError: pass
print("calls rows read:", len(rows), "keys:", sorted(rows[-1].keys()) if rows else None)
by = collections.Counter(r.get("src") for r in rows[-96:]); print("src of the last 96:", dict(by))
def get(tk):
    req = urllib.request.Request("https://api.elections.kalshi.com/trade-api/v2/markets/" + tk, headers={"User-Agent": "starship-market-agent/1.0"})
    with urllib.request.urlopen(req, timeout=8) as r: return json.loads(r.read().decode())["market"]
bad = [r for r in rows[-96:] if r.get("src") != "kalshi"]
print("rounds that used a fallback:", len(bad), "of", len(rows[-96:]))
agree = disagree = 0
for r in bad[:14]:
    tk = r.get("ticker") or r.get("tk")
    if not tk: print("no ticker in row"); break
    try:
        m = get(tk)
        res = {"yes": "UP", "no": "DOWN"}.get(m.get("result"), None)
        print("%s src=%-22s ours=%-4s kalshi=%-4s status=%s close=%s settle=%s" % (tk[-14:], r.get("src"), r.get("outcome"), res, m.get("status"), (m.get("close_time") or "")[11:19], (m.get("settlement_ts") or m.get("expiration_time") or "")[11:19]))
        if res and r.get("outcome") in ("UP", "DOWN"):
            if res == r.get("outcome"): agree += 1
            else: disagree += 1
    except Exception as e:
        print(tk[-14:], "fetch failed:", str(e)[:100])
    time.sleep(0.4)
print("estimate vs Kalshi's real result: agree %d, disagree %d" % (agree, disagree))
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
