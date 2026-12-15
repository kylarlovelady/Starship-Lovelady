#!/bin/bash
# QUEUE-OK
# Read-only: how often does the recorded Kalshi quote change? (If the recorder polls Kalshi every few seconds, spot price can run ahead of the stored quote.) Uses the newest finished tick day. Output memory/inbox/quote-staleness.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/quote-staleness.md
{ echo "# Quote staleness ($(date '+%a %d %H:%M'))"; python3 - <<'PY'
import glob, json, os, statistics
f = sorted(glob.glob(os.path.expanduser("~/market-data/ticks-*.jsonl")))[-1]; print(f)
prev = None; runs = []; start = None; n = 0; dts = []; lt = None
for l in open(f):
    try: r = json.loads(l)
    except ValueError: continue
    k = r.get("k") or {}; q = (k.get("yes_bid_dollars"), k.get("yes_ask_dollars"), k.get("ticker"))
    t = r["t"]; n += 1
    if lt: dts.append(t - lt)
    lt = t
    if q != prev:
        if start is not None: runs.append(t - start)
        start = t; prev = q
    if n > 60000: break
print("rows", n, "median seconds between rows %.2f" % statistics.median(dts))
runs.sort() or runs.append(0.0); print("quote unchanged for (seconds): median %.1f, p75 %.1f, p90 %.1f, max %.1f; %d changes in %d rows" % (statistics.median(runs), runs[int(.75*len(runs))], runs[int(.9*len(runs))], runs[-1], len(runs), n))
print("keys in a row:", sorted(r.keys())); print("keys in k:", sorted(k.keys())); print("keys in ks.cur:", sorted(((r.get("ks") or {}).get("cur") or {}).keys())[:40])
PY
} > "$OUT" 2>&1
echo done
