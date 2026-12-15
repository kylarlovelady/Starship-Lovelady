#!/bin/bash
# QUEUE-OK
# The HA config folder is owned by root, so copy the new Jarvis agent in with docker cp (as the container's root), keep a backup of the old one, restart HA, report.
OUT=~/starship/memory/inbox/agent-install.md
{
echo "# agent install ($(date '+%a %d %H:%M'))"
D=/config/custom_components/jarvis_hub
docker exec homeassistant sh -c "[ -f $D/conversation.py.bak-alarmd ] || cp $D/conversation.py $D/conversation.py.bak-alarmd" && echo "backup ok"
docker cp ~/starship/ha/custom_components/jarvis_hub/conversation.py homeassistant:$D/conversation.py && echo "copied conversation.py"
docker exec homeassistant sh -c "grep -c 8096 $D/conversation.py"
docker restart homeassistant >/dev/null 2>&1
for i in $(seq 1 20); do sleep 10; curl -s -m 5 -o /dev/null -w "%{http_code}" http://127.0.0.1:8123/ | grep -q "^[2-4]" && break; done; sleep 30
curl -s -m 5 -o /dev/null -w "HA web: %{http_code}\n" http://127.0.0.1:8123/
docker logs --since 3m homeassistant 2>&1 | grep -i -E "jarvis_hub|alarmd|Traceback" | tail -5 | cut -c1-220
systemctl is-active hub-satellite
} > "$OUT" 2>&1
echo done
