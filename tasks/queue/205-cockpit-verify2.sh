#!/bin/bash
# QUEUE-OK
# Install the new Cockpit page, then compare the Cockpit's numbers with Kalshi's raw public data taken at the same moment.
sleep 150
cp ~/starship/markets/cockpit.html ~/crew-web/cockpit.html
H=loveladymainaihub.taild703ca.ts.net; B=https://api.elections.kalshi.com/trade-api/v2
for i in 1 2 3 4 5 6; do curl -s -m 5 http://$H:8097/quote | grep -q ladder_yes && break; sleep 15; done
for n in 1 2 3; do
  Q=$(curl -s -m 5 http://$H:8097/quote)
  TK=$(echo "$Q" | python3 -c "import sys,json;print(json.load(sys.stdin).get('ticker',''))")
  R=$(curl -s -m 5 "$B/markets/$TK/orderbook?depth=3")
  M=$(curl -s -m 5 "$B/markets/$TK")
  echo "--- sample $n"
  echo "$Q" | python3 -c "
import sys,json
q=json.load(sys.stdin); print('cockpit:',{k:q.get(k) for k in ('ticker','strike','close_ep','yes_bid','yes_ask','volume','oi','last','state','age_book')}); print('checks:',q.get('checks')); print('prev:',q.get('prev')); print('trades:',(q.get('trades') or [])[:2])"
  echo "$R" | python3 -c "
import sys,json
o=json.load(sys.stdin)['orderbook_fp']; y=max(float(x[0]) for x in o['yes_dollars']); n=max(float(x[0]) for x in o['no_dollars']); print('kalshi raw book: best yes bid',y*100,'best no bid',n*100,'=> yes ask',round(100-n*100,1))"
  echo "$M" | python3 -c "
import sys,json
m=json.load(sys.stdin)['market']; print('kalshi market: strike',m.get('floor_strike'),'volume',m.get('volume_fp'),'oi',m.get('open_interest_fp'),'last',m.get('last_price_dollars'),'close',m.get('close_time'))"
  sleep 4
done
echo "HTTP /hist points: $(curl -s -m 5 http://$H:8097/hist | python3 -c "import sys,json;print(len(json.load(sys.stdin)['h']))")"
