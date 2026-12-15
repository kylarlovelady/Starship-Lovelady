#!/bin/bash
# QUEUE-OK
# Read-only: where does the time go on a Jarvis reply? Last conversation traces and timings (text trimmed), pipeline settings names, whisper model.
OUT=~/starship/memory/inbox/latency.md
{ echo "# Jarvis latency ($(date '+%a %d %H:%M'))"
echo "## trace.jsonl last 6 (trimmed)"; tail -6 ~/voice-data/trace.jsonl 2>&1 | cut -c1-420
echo "## conversations last 4 keys+timings"; tail -4 ~/voice-data/conversations.jsonl 2>&1 | python3 -c "
import sys,json
for l in sys.stdin:
    try: d=json.loads(l)
    except ValueError: continue
    print({k:(v if not isinstance(v,str) else v[:60]) for k,v in d.items()})"
echo "## whisper container cmd"; ps aux | grep wyoming_faster_whisper | grep -v grep | cut -c60-260
echo "## load"; uptime; echo "## HA times, last 15m"; docker logs --since 15m homeassistant 2>&1 | grep -i -E "pipeline|took|slow|delay|openai|eleven" | tail -15 | cut -c1-230
} > "$OUT" 2>&1
echo done
