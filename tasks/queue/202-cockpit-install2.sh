#!/bin/bash
# QUEUE-OK
# Copy the new Cockpit page to the web folder and check the fast quote feed.
cp ~/starship/markets/cockpit.html ~/crew-web/cockpit.html
H=loveladymainaihub.taild703ca.ts.net
for i in 1 2 3 4; do
  r=$(curl -s -m 5 http://$H:8097/quote); echo "try $i: $(echo "$r" | cut -c1-230)"
  echo "$r" | grep -q '"yes_bid": [0-9]' && break; sleep 20
done
for i in 1 2 3; do curl -s -m 5 -o /dev/null -w "quote ms: %{time_total}\n" http://$H:8097/quote; done
