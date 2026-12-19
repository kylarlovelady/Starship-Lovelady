#!/bin/bash
# QUEUE-OK
# Installs the Kalshi Cockpit page next to the Live View and keeps it updated every 3 minutes. No keys, no sudo.
cp ~/starship/markets/cockpit.html ~/crew-web/cockpit.html
grep -q "cockpit.html" ~/crew-update.sh || echo 'cp ~/starship/markets/cockpit.html ~/crew-web/cockpit.html' >> ~/crew-update.sh
ls -l ~/crew-web/cockpit.html | cut -c1-80
grep -c cockpit ~/crew-update.sh
sleep 20
echo "collector service: $(systemctl is-active market-agent)"
echo "mybets endpoint:"; curl -s -m 5 http://loveladymainaihub.taild703ca.ts.net:8097/mybets | cut -c1-200
