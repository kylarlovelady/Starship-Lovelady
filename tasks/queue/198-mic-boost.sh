#!/bin/bash
# QUEUE-OK
# Kylar (12-18): Jarvis only hears him when he yells. The mic signal is weak (peaks 1,200-4,800 of 32,767) although the USB mic is already at 100% hardware gain. Add a 2.5x software boost to the satellite mic (wake word and speech-to-text both hear it), keep the strict wake settings for now, restart the satellite. Backup run-hub.sh first.
cd ~/wyoming-satellite || exit 1
[ -f run-hub.sh.bak-boost ] || cp run-hub.sh run-hub.sh.bak-boost
grep -q "mic-volume-multiplier" run-hub.sh || sed -i "s#^--mic-command \(.*\) \\\\\$#--mic-command \1 \\\\\n--mic-volume-multiplier 2.5 \\\\#" run-hub.sh
bash -n run-hub.sh || { cp run-hub.sh.bak-boost run-hub.sh; echo "syntax bad, restored"; exit 1; }
grep -n "mic-" run-hub.sh | cut -c1-120
pkill -f wyoming_satellite; sleep 12
OUT=~/starship/memory/inbox/mic-boost.md
{ echo "# mic boost ($(date '+%a %d %H:%M'))"; grep -n "mic-" run-hub.sh | cut -c1-120; systemctl is-active hub-satellite; journalctl -u hub-satellite --since "-1 min" --no-pager 2>&1 | grep -v "Mic service" | tail -4 | cut -c1-170; } > "$OUT" 2>&1
echo done
