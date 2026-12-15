#!/bin/bash
# QUEUE-OK
# Read-only: Jarvis stuck on "listening". State, satellite log, sound cards, wake clips in the last hour.
OUT=~/starship/memory/inbox/stuck-listening.md
{
echo "# Stuck listening ($(date '+%a %d %H:%M'))"
echo "state file: $(cat /tmp/hub-state 2>&1) (changed $(( $(date +%s) - $(stat -c %Y /tmp/hub-state) )) s ago)"
echo "## sound cards"; cat /proc/asound/cards | grep -v "^ *[A-Za-z]*-" | cut -c1-80; aplay -l 2>&1 | grep -i -E "card [0-9]" | cut -c1-90
echo "## satellite log, since 09:25"; journalctl -u hub-satellite --since "09:25" --no-pager 2>&1 | grep -v "Mic service" | tail -40 | cut -c1-200
echo "## HA assist log, last 40m"; docker logs --since 40m homeassistant 2>&1 | grep -i -E "assist|pipeline|satellite|stt|tts|wyoming|timeout|error" | tail -25 | cut -c1-230
echo "## recent clips"; ls -lt ~/voice-data/home-mic 2>/dev/null | head -8
echo "## whisper/piper containers"; docker ps --format '{{.Names}} {{.Status}}' | grep -i -E "whisper|piper|wake"
} > "$OUT" 2>&1
echo done
