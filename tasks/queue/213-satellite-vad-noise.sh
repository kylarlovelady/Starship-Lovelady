#!/bin/bash
# QUEUE-OK
# Echo 2026-12-19: why do 4-word questions record 11-49 s? Read-only. Prints HA version, satellite flags, VAD availability, tail noise of recent clips.
OUT=~/starship/memory/inbox/satellite-vad.md
{
echo "# Satellite VAD and noise check ($(date '+%a %d %H:%M'))"
echo "## HA version (container image label / python)"
docker exec homeassistant python3 -c "import homeassistant.const as c;print(c.__version__)" 2>&1 | tail -1
echo "## satellite run script flags (names only, no secrets in this file)"
grep -E '^\s*--' ~/wyoming-satellite/run-hub.sh 2>&1 | sed 's/\\$//' | head -40
echo "## 64-bit OS?"; uname -m; getconf LONG_BIT
echo "## silero VAD installed in satellite venv?"
~/wyoming-satellite/.venv/bin/pip list 2>/dev/null | grep -i -E 'silero|wyoming|webrtc|speex' || echo "no pip list / not found"
echo "## satellite --help mentions of vad / noise / gain"
~/wyoming-satellite/.venv/bin/python3 -m wyoming_satellite --help 2>&1 | grep -i -E 'vad|noise|gain|stt-stop' | head -20
echo "## noise per clip: overall RMS, first 1 s RMS (speech not started), last 2 s RMS (should be quiet if the tail is silence)"
python3 - <<'PY'
import glob, os, wave, array, math
def rms(a):
    return int(math.sqrt(sum(x*x for x in a)/len(a))) if len(a) else 0
files = sorted(glob.glob(os.path.expanduser('~/voice-data/home-mic/*-stt.wav')), key=os.path.getmtime)[-10:]
for f in files:
    try:
        w = wave.open(f); n = w.getnframes(); sr = w.getframerate(); raw = w.readframes(n)
        a = array.array('h'); a.frombytes(raw[:len(raw)//2*2])
        if len(a) < sr*3: continue
        wins = [rms(a[i:i+sr]) for i in range(0, len(a)-sr+1, sr)]
        floor = max(1, min(wins)); loud = sum(1 for x in wins if x > floor*1.5)
        print(f"{os.path.basename(f)} {n/sr:.0f}s rms_all={rms(a)} first1s={wins[0]} last2s={rms(a[-sr*2:])} quietest_s={floor} loud_seconds={loud}")
    except Exception as e:
        print(os.path.basename(f), 'err', e)
PY
} > "$OUT" 2>&1
echo done
