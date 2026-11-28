#!/bin/bash
# QUEUE-OK
# read-only: did the agent restart on v10.3 and is v_mult25 trading? live must stay off.
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/kalshi-mult25.md
{ echo "# v_mult25 check (queue 127, $(date '+%a %d %H:%M'))"; echo '```'
  echo "agent: $(systemctl is-active market-agent 2>&1); repo: $(cd ~/starship && git log --oneline | head -1)"
  echo "live flags: $(cat ~/market-data/run.json 2>/dev/null | head -c 200)"
  echo "v_mult25 rows: $(grep -c '"s": "v_mult25"' ~/market-data/trades.jsonl 2>/dev/null)"
  grep '"s": "v_mult25"' ~/market-data/trades.jsonl 2>/dev/null | tail -8 | cut -c1-330
  echo '```'; } > "$OUT" 2>&1
cat "$OUT"
