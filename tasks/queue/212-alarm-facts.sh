#!/bin/bash
# QUEUE-OK
# Echo, read-only facts for the room-alarm design: what alarmd has saved right now (times and rooms only), its health, the Pi clock sync, the speaker volume, and how the satellite recording clips are cut (clip lengths show how long the end-of-speech wait is). Changes nothing.
OUT=~/starship/memory/inbox/alarm-facts.md
{
echo "# Alarm facts ($(date '+%a %d %H:%M'))"
echo "## alarmd health"; curl -s -m 5 http://127.0.0.1:8096/health | cut -c1-600; echo
echo "## alarmd saved items"; curl -s -m 5 http://127.0.0.1:8096/list | python3 -c "
import sys,json,datetime
try: d=json.load(sys.stdin)
except Exception as e: print('read error',e); sys.exit()
for i in d.get('items',[]): print(i.get('id'),i.get('kind'),i.get('room'),i.get('label'),i.get('hhmm'),i.get('days'),datetime.datetime.fromtimestamp(i.get('due',0)).strftime('%a %H:%M'),'on' if i.get('on') else 'off')
print(len(d.get('items',[])),'items')"
echo "## clock"; timedatectl 2>&1 | grep -i -E "synchron|NTP|Time zone" 
echo "## speaker volume (card V3)"; amixer -c V3 scontents 2>&1 | head -12
echo "## last 12 home mic clips: size (bytes, 16 kHz mono 16-bit = 32000 per second) = seconds recorded per utterance"
ls -t ~/voice-data/home-mic/*-stt.wav 2>/dev/null | head -12 | while read f; do s=$(stat -c %s "$f"); echo "$(basename "$f") $s bytes = $((s/32000)) s"; done
echo "## satellite run flags (names only)"; grep -E "vad|silence|timeout|auto-gain|noise|volume|wake" ~/wyoming-satellite/run-hub.sh ~/run-hub.sh 2>/dev/null | cut -c1-300
echo "## load"; uptime
} > "$OUT" 2>&1
echo done
