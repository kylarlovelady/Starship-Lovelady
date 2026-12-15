#!/bin/bash
# QUEUE-OK
# Unmute the home Jarvis mic (Kylar asked 2026-12-15 09:05): removes ~/hub-dashboard/muted, then reports the state.
rm -f ~/hub-dashboard/muted ~/.mic-unmute-at
sleep 2
OUT=~/starship/memory/inbox/mic-state.md
{ echo "# Mic state ($(date '+%a %d %H:%M'))"; [ -e ~/hub-dashboard/muted ] && echo "STILL MUTED" || echo "UNMUTED (mute file gone)"; curl -s -m 5 http://127.0.0.1:8098/mic; echo; systemctl is-active hub-satellite; } > "$OUT" 2>&1
echo done
