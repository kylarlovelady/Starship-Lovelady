#!/bin/bash
# QUEUE-OK
# Fix: USB sound card numbers moved (mic is now card 2, was 3; the Pebble speaker is not detected at all). Point the mic at the card by NAME so it survives re-numbering, then restart the satellite. Backup first.
cd ~/wyoming-satellite || exit 1
[ -f run-hub.sh.bak-name ] || cp run-hub.sh run-hub.sh.bak-name
sed -i "s#hub-mic.py plughw:3,0#hub-mic.py plughw:CARD=AC44,DEV=0#" run-hub.sh
bash -n run-hub.sh || { cp run-hub.sh.bak-name run-hub.sh; echo "syntax bad, restored"; exit 1; }
grep -n "mic-command" run-hub.sh
arecord -D plughw:CARD=AC44,DEV=0 -r 16000 -c 1 -f S16_LE -d 1 /tmp/mictest.wav 2>&1 | tail -2
pkill -f wyoming_satellite; sleep 10
OUT=~/starship/memory/inbox/mic-fix.md
{ echo "# Mic fix ($(date '+%a %d %H:%M'))"; systemctl is-active hub-satellite; journalctl -u hub-satellite --no-pager -n 8 2>&1 | cut -c1-170; echo "## sound cards"; cat /proc/asound/cards; echo "## usb"; lsusb | cut -c1-100; } > "$OUT" 2>&1
echo done
