#!/bin/bash
# QUEUE-OK
# Is the live ladder running? Waits for the collector to restart on the new code, then reads /ladder.
sleep 120
H=loveladymainaihub.taild703ca.ts.net
curl -s -m 5 http://$H:8097/ladder | python3 -c "import sys,json;d=json.load(sys.stdin);[print(k,v) for k,v in d['summary'].items()]" 2>&1 | cut -c1-300
journalctl -u market-agent --no-pager -n 5 2>/dev/null | cut -c1-160
