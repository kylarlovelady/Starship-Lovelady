#!/bin/bash
# QUEUE-OK
# Re-check Cockpit backend using the Tailscale name (same as queue 199). No keys, no sudo.
H=loveladymainaihub.taild703ca.ts.net
for i in 1 2 3; do
  r=$(curl -s -m 5 http://$H:8097/mybets)
  echo "try $i: $(echo "$r" | cut -c1-200)"
  echo "$r" | grep -q '"bal"' && break
  sleep 25
done
echo "page: $(curl -s -m 5 -o /dev/null -w '%{http_code}' http://$H:8095/cockpit.html)"
echo "repo marker on Pi: $(sed -n 2p ~/starship/markets/collector.py | cut -c1-60)"
echo "service since: $(systemctl show market-agent -p ActiveEnterTimestamp --value)"
journalctl -u market-agent --no-pager -n 8 2>/dev/null | cut -c1-160
