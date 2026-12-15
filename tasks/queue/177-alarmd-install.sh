#!/bin/bash
# QUEUE-OK
# Install timers and alarms (alarmd): build and start the container (restart unless-stopped), test it, then install the new Jarvis agent into Home Assistant and restart HA. Rings the speaker for 3 seconds as a test.
set -u
OUT=~/starship/memory/inbox/alarmd-install.md
{
echo "# alarmd install ($(date '+%a %d %H:%M'))"
mkdir -p ~/voice-data/alarms
cd ~/starship/voice/alarmd-docker && docker build -q -t alarmd . 2>&1 | tail -3
docker rm -f alarmd >/dev/null 2>&1
docker run -d --name alarmd --restart unless-stopped --network host --device /dev/snd -e TZ_NAME=America/Chicago -e ALARM_SPEAKER=plughw:CARD=V3,DEV=0 -v ~/starship/voice/alarmd.py:/app/alarmd.py:ro -v ~/voice-data/alarms:/data alarmd 2>&1 | cut -c1-20
sleep 4
echo "## health"; curl -s -m 5 http://127.0.0.1:8096/health; echo
echo "## say tests"
curl -s -m 5 -X POST -d '{"text":"set a timer for 20 minutes"}' http://127.0.0.1:8096/say; echo
curl -s -m 5 -X POST -d '{"text":"cancel the timer"}' http://127.0.0.1:8096/say; echo
echo "## 3 second ring test (you should hear beeps)"; curl -s -m 5 -X POST -d '{}' http://127.0.0.1:8096/test_ring; sleep 3; curl -s -m 5 -X POST -d '{}' http://127.0.0.1:8096/stop; echo
sleep 1; curl -s -m 5 http://127.0.0.1:8096/health | python3 -c "import sys,json; d=json.load(sys.stdin); print('\n'.join(d['log']))"
echo "## install agent into Home Assistant"
mkdir -p ~/homeassistant/custom_components/jarvis_hub && cp ~/starship/ha/custom_components/jarvis_hub/*.py ~/starship/ha/custom_components/jarvis_hub/manifest.json ~/homeassistant/custom_components/jarvis_hub/ && echo copied
docker restart homeassistant >/dev/null 2>&1; for i in $(seq 1 20); do sleep 10; curl -s -m 5 -o /dev/null -w "%{http_code}" http://127.0.0.1:8123/ | grep -q "^[2-4]" && break; done; sleep 20
curl -s -m 5 -o /dev/null -w "HA web: %{http_code}\n" http://127.0.0.1:8123/
docker logs --since 2m homeassistant 2>&1 | grep -i -E "jarvis_hub|alarmd" | tail -5 | cut -c1-200
} > "$OUT" 2>&1
echo done
