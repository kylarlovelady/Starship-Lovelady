#!/bin/bash
# QUEUE-OK
# Kalshi cleanup check (read-only): is the agent on the cleaned set, are v_mult25 and v_take25_flip trading, is live OFF. Writes memory/inbox/kalshi-cleanup-check.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-cleanup-check.md
{ echo "# Kalshi cleanup check (queue 129, $(date '+%a %d %H:%M'))"; echo '```'
  echo "repo: $(cd ~/starship && git log --oneline | head -1)"
  systemctl is-active market-agent 2>&1 | head -1
  python3 -c "import sim; print('active variants:', sorted(sim.VARIANTS)); print('retired:', len(sim.VARIANTS_RETIRED))" 2>&1 | fold -w 160
  python3 - <<'PY'
import json, os
D = os.path.expanduser("~/market-data")
print("run.json:", {k: v for k, v in json.load(open(D + "/run.json")).items() if k in ("active", "live", "strategy", "start")})
want = ("v_mult25", "v_take25_flip", "v_take25", "v_edge10_s100", "v_hold_s100", "v_snipe", "v_x")
cnt = {}
for l in os.popen("tail -n 40000 %s/trades.jsonl" % D):
    try: r = json.loads(l)
    except ValueError: continue
    s = r.get("s") or ""
    cnt[s] = cnt.get(s, 0) + 1
for s in sorted(cnt):
    if s.startswith(want) or s in want: print("%-24s rows in last 40000: %d" % (s, cnt[s]))
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
