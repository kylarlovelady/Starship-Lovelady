#!/bin/bash
# QUEUE-OK
# Read-only: is the practice simulation writing at all? File times, newest trade rows, state of the wallets, and the agent's own recent messages. Writes memory/inbox/kalshi-sim-alive.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-sim-alive.md
{ echo "# Sim alive? (queue 146, $(date '+%a %d %H:%M'))"; echo '```'
  ls -la --time-style=+%a_%H:%M ~/market-data/trades.jsonl ~/market-data/sim_windows.jsonl ~/market-data/calls.jsonl ~/market-data/snapshots.jsonl ~/market-data/state.json 2>&1 | awk '{print $6, $7, $5}'
  echo "--- newest 6 trade rows:"; tail -n 6 ~/market-data/trades.jsonl | python3 -c "
import sys, json, time
for l in sys.stdin:
    try: r = json.loads(l)
    except ValueError: continue
    print(time.strftime('%a %H:%M:%S', time.localtime(r['t'])), r.get('s'), r.get('a'), r.get('side'), (r.get('why') or '')[:90])"
  echo "--- state.json sim summary:"
  python3 - <<'PY'
import json, os, time
S = json.load(open(os.path.expanduser("~/market-data/state.json")))
sim = S.get("sim") or {}
print("sim keys:", sorted(sim.keys()))
print("win start:", time.strftime("%a %H:%M", time.localtime(sim["win"])) if sim.get("win") else None, "| ticker:", sim.get("ticker"), "| ready:", sim.get("ready"), "| pending rounds:", len(sim.get("pending", [])), "| marks:", sim.get("mk"))
acc = sim.get("acc") or {}
print("wallets in state:", len(acc))
for n in ("v_mult25_raw", "v_engulf100", "v_mom3_100", "v_hold_s100_wkend", "v_hold_s100_nyam", "v_take25", "hold"):
    a = acc.get(n)
    print(" ", n, None if not a else {"bal": round(a.get("bal", 0), 2), "pos": a.get("pos"), "round trades": (a.get("w") or {}).get("trades")})
print("S keys:", sorted(S.keys())[:25], "| last error:", S.get("last_error") or sim.get("error"))
PY
  echo "--- agent messages (last 40):"; systemctl status market-agent --no-pager -n 40 2>&1 | tail -n 40 | cut -c1-200
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
