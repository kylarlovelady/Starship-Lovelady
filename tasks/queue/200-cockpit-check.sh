#!/bin/bash
# QUEUE-OK
# Checks the Cockpit backend is live (mybets endpoint) and the page is served. No keys, no sudo.
for i in 1 2 3; do
  r=$(curl -s -m 5 http://127.0.0.1:8097/mybets)
  echo "try $i: $(echo "$r" | cut -c1-160)"
  echo "$r" | grep -q '"bal"' && break
  sleep 20
done
echo "collector.py v-line: $(sed -n 2p ~/starship/markets/collector.py | cut -c1-90)"
echo "collector uptime: $(systemctl show market-agent -p ActiveEnterTimestamp --value)"
echo "page: $(curl -s -m 5 -o /dev/null -w '%{http_code}' http://127.0.0.1:8095/cockpit.html)"
