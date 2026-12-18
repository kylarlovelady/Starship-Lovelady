#!/bin/bash
# QUEUE-OK
# Read-only: how can we make the home mic louder and stop "stuck listening"? Satellite options, current run-hub.sh (no keys), mixer controls of the USB mic, recent wake clip loudness.
OUT=~/starship/memory/inbox/wake-mic-gain.md
{ echo "# wake / mic gain look ($(date '+%a %d %H:%M'))"
echo "## run-hub.sh"; grep -v -i -E 'key|token|secret|pass' ~/wyoming-satellite/run-hub.sh | cut -c1-260
echo "## satellite options (mic / vad / timeout)"; ~/wyoming-satellite/.venv/bin/python3 -m wyoming_satellite --help 2>&1 | grep -i -E "mic-|vad|timeout|noise|gain|volume|refractory|wake" | cut -c1-160
echo "## USB mic mixer"; amixer -c AC44 scontrols 2>&1 | head; amixer -c AC44 sget Mic 2>&1 | tail -6; amixer -c AC44 sget Capture 2>&1 | tail -6
echo "## openwakeword args"; docker inspect openwakeword --format '{{join .Args " "}}'
} > "$OUT" 2>&1
echo done
