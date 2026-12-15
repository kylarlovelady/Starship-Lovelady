#!/bin/bash
# QUEUE-OK
# Read-only (stats only, no audio leaves the Pi): every wake-up since 10:00 today: time, how long it listened, how loud, what the satellite logged. For tuning against TV false triggers.
OUT=~/starship/memory/inbox/false-trigger.md
python3 ~/starship/tasks/jarvis_watch.py >/dev/null 2>&1
{
echo "# False trigger review ($(date '+%a %d %H:%M'))"
echo "## wake-log rows today"; python3 - <<'PY'
import json, os, time
p = os.path.expanduser("~/voice-data/wake-log.jsonl"); t0 = time.mktime(time.strptime(time.strftime("%Y-%m-%d 09:00"), "%Y-%m-%d %H:%M"))
for l in open(p):
    try: r = json.loads(l)
    except ValueError: continue
    if r.get("t", 0) >= t0: print(time.strftime("%H:%M:%S", time.localtime(r["t"])), {k: v for k, v in r.items() if k not in ("t", "id")})
PY
echo "## satellite events since 10:00 (no mic spam)"; journalctl -u hub-satellite --since "10:00" --no-pager 2>&1 | grep -v "Mic service" | cut -c1-210 | tail -40
echo "## wake word threshold"; ps aux | grep wyoming_openwakeword | grep -v grep | grep -o "threshold [0-9.]*"
echo "## stt clip lengths today"; ls -l --time-style=+%H:%M ~/voice-data/home-mic/*-stt.wav 2>/dev/null | awk '{print $6, int($5/32000) "s"}' | tail -12
echo "## satellite vad / timeout options"; ~/wyoming-satellite/script/run --help 2>/dev/null | grep -i -E "vad|timeout|noise|auto-gain|volume-mult" | cut -c1-150
} > "$OUT" 2>&1
echo done
