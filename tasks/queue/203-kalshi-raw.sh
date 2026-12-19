#!/bin/bash
# QUEUE-OK
# Print Kalshi's public raw data for the current 15-min BTC market (no keys) so the Cockpit can be checked field by field.
B=https://api.elections.kalshi.com/trade-api/v2
M=$(curl -s -m 8 "$B/markets?series_ticker=KXBTC15M&status=open&limit=3")
echo "$M" | python3 -c "
import sys,json
d=json.load(sys.stdin)
for m in d.get('markets',[]): print(json.dumps(m)[:1800]); print()
tk=d['markets'][0]['ticker']; open('/tmp/tk','w').write(tk)"
TK=$(cat /tmp/tk)
echo "=== ORDERBOOK $TK"; curl -s -m 8 "$B/markets/$TK/orderbook?depth=5" | cut -c1-900
echo; echo "=== TRADES"; curl -s -m 8 "$B/markets/trades?ticker=$TK&limit=5" | cut -c1-900
echo; echo "=== SERIES"; curl -s -m 8 "$B/series/KXBTC15M" | cut -c1-700
echo; echo "=== LAST SETTLED"; curl -s -m 8 "$B/markets?series_ticker=KXBTC15M&status=settled&limit=1" | cut -c1-1500
