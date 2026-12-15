#!/bin/bash
# QUEUE-OK
# Read-only: how every active practice wallet has done since the Nov 28 restart, plus last 7 days and rounds logged per day. Writes memory/inbox/kalshi-update-1215.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-update-1215.md
{ echo "# Kalshi update (queue 180, $(date '+%a %d %H:%M'), practice money only)"; echo '```'
  timeout 280 python3 - <<'PY'
import leaderboard as L, time, calendar, json, os, datetime
import sim
res, ev, n = L.load()
t0 = calendar.timegm((2026, 11, 28, 22, 20, 0)); t7 = time.time() - 7 * 86400
print("run.json:", {k: v for k, v in json.load(open(os.path.expanduser("~/market-data/run.json"))).items() if k in ("active", "live", "strategy", "start")})
print("%-18s %6s %9s %5s %8s %6s | %6s %9s %5s | %s" % ("wallet", "rounds", "profit", "win%", "avg/rnd", "drop", "r7", "last7", "win%", "1st half / 2nd half"))
for s in sorted(sim.VARIANTS) + ["hold"]:
    rr = []
    for tk, rs in ev.get(s, {}).items():
        x = L.round_pnl(rs, res[tk]) if tk in res else None
        if x and x["t"] >= t0: rr.append(x)
    rr.sort(key=lambda x: x["t"])
    if not rr: print("%-18s no settled rounds since the restart" % s); continue
    v = [x["pnl"] for x in rr]; w = [x["pnl"] for x in rr if x["t"] >= t7]; h = len(v) // 2
    print("%-18s %6d %+9.0f %4.0f%% %+8.2f %6.0f | %6d %+9.0f %4.0f%% | %+.0f / %+.0f" % (s, len(v), sum(v), 100.0*sum(1 for x in v if x>0)/len(v), sum(v)/len(v), L.drop(v), len(w), sum(w), 100.0*sum(1 for x in w if x>0)/max(1,len(w)), sum(v[:h]), sum(v[h:])))
days = {}
for tk in set(tk for d in ev.values() for tk in d):
    t = None
    for d in ev.values():
        if tk in d: t = d[tk][0]["t"]; break
    if t and t >= t0: days.setdefault(datetime.datetime.utcfromtimestamp(t - 6 * 3600).strftime("%a %d"), set()).add(tk)
print("rounds with any practice trade per day (Central):", {k: len(v) for k, v in sorted(days.items(), key=lambda kv: kv[0][-2:])})
PY
  echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
