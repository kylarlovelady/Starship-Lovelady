#!/bin/bash
# QUEUE-OK
# Ledger run 6 (read-only, practice money): count raw trade rows and settled rounds for the four new crowd wallets (leaderboard.py hides any wallet under 20 settled rounds), plus when the market agent last started and which sim.py commit the Pi has.
cd ~/starship/markets || exit 1
echo "== Pi repo head =="; git -C ~/starship log -1 --format='%h %ad %s' --date=format:'%a %H:%M' 2>&1 | cut -c1-120
echo "== market-agent started =="; systemctl show market-agent -p ActiveEnterTimestamp 2>&1 | cut -c1-100
echo "== new wallets: raw rows and settled rounds =="
timeout 200 python3 - <<'PY' 2>&1 | cut -c1-200
import json, os, sys
from collections import defaultdict
sys.path.insert(0, ".")
from wallet_curve import outcomes
from leaderboard import round_pnl
D = os.path.join(os.path.expanduser("~"), "market-data")
want = ("v_prev100", "v_prev45_100", "v_mom15_100", "v_consensus100")
res = outcomes()
ev = defaultdict(lambda: defaultdict(list))
for l in open(os.path.join(D, "trades.jsonl")):
    try: r = json.loads(l)
    except ValueError: continue
    s = r.get("s")
    if s in want and not r.get("live") and r.get("a") in ("BUY", "SELL") and r.get("c") and r.get("px"):
        ev[s][r.get("ticker")].append(r)
for s in want:
    d = ev.get(s, {})
    rr = [x for x in (round_pnl(rs, res[tk]) for tk, rs in d.items() if tk in res) if x]
    pnl = sum(x["pnl"] for x in rr); wins = sum(1 for x in rr if x["pnl"] > 0); stake = sum(x["stake"] for x in rr)
    print(s, "tickers_traded", len(d), "settled_rounds", len(rr), "wins", wins, "profit", round(pnl, 2), "staked", round(stake, 2))
PY
