#!/bin/bash
# QUEUE-OK
# Echo (Jarvis Engineer), read-only: is cloud speech-to-text faster than the local Whisper (6.8 s for 8.8 s of speech on 12-15)? Times the SAME recent clip through the phone brain (cloud STT + answer + voice, one POST) with python timers (the old script 181 needed /usr/bin/time, which is missing), times local Whisper again, and lists what the Home Assistant Jarvis pipeline uses plus whether .storage is writable and which image HA runs, so the switch to cloud STT can be planned safely. Changes nothing.
OUT=~/starship/memory/inbox/stt-compare.md
{
echo "# STT cloud vs local ($(date '+%a %d %H:%M'))"
CLIP=$(ls -t ~/voice-data/home-mic/*-stt.wav 2>/dev/null | while read f; do s=$(stat -c %s "$f"); [ "$s" -gt 60000 ] && [ "$s" -lt 400000 ] && echo "$f" && break; done)
echo "clip: $CLIP ($(stat -c %s "$CLIP" 2>/dev/null) bytes)"
~/wyoming-satellite/.venv/bin/python3 - "$CLIP" <<'PY'
import asyncio, sys, time, wave, json, urllib.request
from wyoming.client import AsyncTcpClient
from wyoming.audio import AudioStart, AudioChunk, AudioStop
from wyoming.asr import Transcribe, Transcript
async def local(path):
    w = wave.open(path, "rb"); rate, width, ch = w.getframerate(), w.getsampwidth(), w.getnchannels(); data = w.readframes(w.getnframes()); secs = w.getnframes() / float(rate)
    for rnd in (1, 2):
        t0 = time.time()
        async with AsyncTcpClient("127.0.0.1", 10300) as c:
            await c.write_event(Transcribe(language="en").event()); await c.write_event(AudioStart(rate=rate, width=width, channels=ch).event())
            for i in range(0, len(data), 2048): await c.write_event(AudioChunk(audio=data[i:i + 2048], rate=rate, width=width, channels=ch).event())
            await c.write_event(AudioStop().event())
            while True:
                e = await c.read_event()
                if e is None: break
                if Transcript.is_type(e.type): print("LOCAL whisper run %d: %.2fs for %.1fs of audio -> %r" % (rnd, time.time() - t0, secs, Transcript.from_event(e).text[:50])); break
    return open(path, "rb").read()
if not sys.argv[1]: print("no clip"); sys.exit()
wav = asyncio.run(local(sys.argv[1]))
for rnd in (1, 2):
    t0 = time.time()
    try:
        req = urllib.request.Request("http://127.0.0.1:8099/ask", data=wav, headers={"Content-Type": "audio/wav"})
        r = urllib.request.urlopen(req, timeout=60); body = r.read()
        print("CLOUD phone brain run %d (cloud STT + answer + voice, whole POST): %.2fs, %d bytes back" % (rnd, time.time() - t0, len(body)))
    except Exception as e: print("CLOUD run %d failed after %.2fs: %s" % (rnd, time.time() - t0, str(e)[:150]))
PY
echo "## last 2 conversation timings"
tail -2 ~/voice-data/conversations.jsonl 2>&1 | python3 -c "
import sys,json
for l in sys.stdin:
    try: d=json.loads(l)
    except ValueError: continue
    print({k:(v if not isinstance(v,str) else v[:50]) for k,v in d.items()})"
echo "## HA pipeline (names only)"
python3 - <<'PY'
import json, os
c = os.path.expanduser("~/homeassistant/.storage/")
try:
    p = json.load(open(c + "assist_pipeline.pipelines"))["data"]
    for x in p.get("items", []): print("pipeline:", {k: x.get(k) for k in ("name","stt_engine","stt_language","tts_engine","conversation_engine")})
except Exception as e: print("pipeline read error:", e)
print(".storage writable by this user:", os.access(c + "assist_pipeline.pipelines", os.W_OK))
try:
    for e in json.load(open(c + "core.config_entries"))["data"]["entries"]:
        if e["domain"] in ("openai_whisper_cloud", "openai_conversation"): print(e["domain"], "options:", {k: v for k, v in e.get("options", {}).items() if "key" not in k.lower() and "prompt" not in k.lower()})
except Exception as e: print("entries read error:", e)
PY
echo "## HA image"; docker ps --format '{{.Names}} {{.Image}}' 2>&1 | grep -i homeassistant
echo "## load"; uptime
} > "$OUT" 2>&1
echo done
