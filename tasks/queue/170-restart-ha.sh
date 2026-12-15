#!/bin/bash
# QUEUE-OK
# Restart Home Assistant (container) so the ElevenLabs voice provider reloads ("Provider tts.elevenlabs_text_to_speech not found"), then report whether it came back and whether the provider error is gone.
OUT=~/starship/memory/inbox/ha-restart.md
docker restart homeassistant >/dev/null 2>&1
for i in $(seq 1 20); do sleep 10; curl -s -m 5 -o /dev/null -w "%{http_code}" http://127.0.0.1:8123/ | grep -q "^[2-4]" && break; done
sleep 25
{
echo "# HA restart ($(date '+%a %d %H:%M'))"
docker ps --format '{{.Names}} {{.Status}}' | grep homeassistant
curl -s -m 5 -o /dev/null -w "HA web: %{http_code}\n" http://127.0.0.1:8123/
echo "## elevenlabs / tts lines since restart"; docker logs --since 4m homeassistant 2>&1 | grep -i -E "eleven|tts|error" | tail -15 | cut -c1-240
echo "## satellite"; systemctl is-active hub-satellite; journalctl -u hub-satellite --since "-3 min" --no-pager 2>&1 | grep -v "Mic service" | tail -6 | cut -c1-200
} > "$OUT" 2>&1
echo done
