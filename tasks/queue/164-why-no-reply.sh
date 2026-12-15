#!/bin/bash
# QUEUE-OK
# Read-only: why did "Hey Jarvis" get no response at 09:10? Satellite and wake word logs, mic level, HA assist log lines. No audio, no keys.
OUT=~/starship/memory/inbox/why-no-reply.md
{
echo "# Why no reply ($(date '+%a %d %H:%M'))"
echo "## hub-satellite last 40 lines"; journalctl -u hub-satellite --no-pager -n 40 2>&1 | cut -c1-200
echo; echo "## openwakeword container last 25"; docker logs --tail 25 openwakeword 2>&1 | cut -c1-200
echo; echo "## HA log, assist/wyoming/satellite lines"; docker logs --since 20m homeassistant 2>&1 | grep -i -E "assist|wyoming|satellite|pipeline|wake|error" | tail -25 | cut -c1-220
echo; echo "## audio devices"; arecord -l 2>&1 | head; aplay -l 2>&1 | head
echo; echo "## muted file?"; ls -la ~/hub-dashboard/muted 2>&1
echo; echo "## satellite process"; ps aux | grep -i -E "wyoming|hub-mic|satellite" | grep -v grep | cut -c1-200
} > "$OUT" 2>&1
echo done
