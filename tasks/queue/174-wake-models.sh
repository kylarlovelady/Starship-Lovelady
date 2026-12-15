#!/bin/bash
# QUEUE-OK
# Read-only: which wake word options does the openwakeword image support, and how is the container started now.
OUT=~/starship/memory/inbox/wake-models.md
{ echo "# wake models ($(date '+%a %d %H:%M'))"
echo "## container args"; docker inspect openwakeword --format '{{join .Args " "}}'
echo "## image options"; docker run --rm rhasspy/wyoming-openwakeword --help 2>&1 | grep -i -E "model|threshold|trigger|refractory|custom" | cut -c1-170
echo "## built-in models"; docker run --rm --entrypoint sh rhasspy/wyoming-openwakeword -c 'ls /usr/src/wyoming_openwakeword/models 2>/dev/null || find / -name "*.tflite" 2>/dev/null | head -20' 2>&1 | head -20
} > "$OUT" 2>&1
echo done
