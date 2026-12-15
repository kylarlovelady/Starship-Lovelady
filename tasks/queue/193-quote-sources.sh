#!/bin/bash
# QUEUE-OK
# Read-only: the stored Kalshi quote 'k' only changes about every 30 s. Do the other stored sources (order book 'ob', 'ks.cur', 'kt') update faster? Output memory/inbox/quote-sources.md
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/quote-sources.md
{ echo "# Quote sources ($(date '+%a %d %H:%M'))"; python3 - <<'PY'
import glob, json, os, statistics
f = sorted(glob.glob(os.path.expanduser("~/market-data/ticks-*.jsonl")))[-1]
last = {}; start = {}; runs = {}; n = 0; ex = []
def top(ob, side):
    try:
        lv = [(float(p), float(s)) for p, s in (ob.get(side) or [])]
        return (max(lv)[0] if side == "yes_dollars" else max(lv)[0]) if lv else None
    except Exception: return None
for l in open(f):
    try: r = json.loads(l)
    except ValueError: continue
    n += 1; t = r["t"]; k = r.get("k") or {}; ks = (r.get("ks") or {}).get("cur") or {}; ob = r.get("ob") or {}
    q = {"k_yes_bid": k.get("yes_bid_dollars"), "ks_yes_bid": ks.get("yes_bid_dollars"), "ob_yes_top": top(ob, "yes_dollars"), "ob_no_top": top(ob, "no_dollars"), "kt": json.dumps(r.get("kt"))[:200], "k_last": k.get("last_price_dollars"), "k_vol": k.get("volume_fp")}
    for name, v in q.items():
        if last.get(name, "x") != v:
            if name in start: runs.setdefault(name, []).append(t - start[name])
            start[name] = t; last[name] = v
    if n in (20000, 30000) : ex.append({kk: vv for kk, vv in q.items() if kk != "kt"} | {"px": r.get("px"), "left": r.get("left"), "ks_ask": ks.get("yes_ask_dollars"), "k_ask": k.get("yes_ask_dollars")})
    if n > 60000: break
for name, rr in runs.items():
    rr.sort(); print("%-12s changes %5d  unchanged median %.1fs  p90 %.1fs" % (name, len(rr), statistics.median(rr), rr[int(.9 * len(rr))]))
print("sample rows:"); [print(e) for e in ex]
print("kt sample:", json.dumps(r.get("kt"))[:300])
PY
} > "$OUT" 2>&1
echo done
