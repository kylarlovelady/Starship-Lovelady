#!/bin/bash
# QUEUE-OK
# Read-only: the satellite says "Mic service disconnected". Look at how the mic is supposed to be served, and what is (not) running.
OUT=~/starship/memory/inbox/mic-service.md
{
echo "# Mic service ($(date '+%a %d %H:%M'))"
echo "## run-hub.sh"; grep -v -i -E 'key|token|secret|pass' ~/wyoming-satellite/run-hub.sh | cut -c1-200
echo "## hub-mic.py head"; head -40 ~/hub-mic.py | grep -v -i -E 'key|token|secret|pass' | cut -c1-160
echo "## listeners"; ss -ltnp 2>/dev/null | grep -E ':8097|:8098|:10700|:10600|:10500' | cut -c1-160
echo "## hub-* units"; systemctl list-units 'hub-*' --all --no-pager 2>&1 | cut -c1-140
echo "## processes with mic/arecord"; ps aux | grep -i -E "hub-mic|arecord|parecord|hub-voice" | grep -v grep | cut -c1-200
echo "## units that mention mic"; grep -l -i "hub-mic\|arecord" /etc/systemd/system/*.service 2>/dev/null
echo "## mic log"; journalctl -u hub-mic --no-pager -n 15 2>&1 | cut -c1-180
echo "## playback"; ls /dev/snd; aplay -L 2>/dev/null | grep -i -E "pebble|usb|plughw" | head
} > "$OUT" 2>&1
echo done
