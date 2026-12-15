#!/bin/bash
# QUEUE-OK
# Read-only timing of each step of a Jarvis reply, so we know where the delay is: (1) speech-to-text on a real recent clip (local Whisper), (2) the brain (/ask, the same call the speaker uses), (3) the ElevenLabs voice for a 12-word sentence with the model Home Assistant uses vs the fast one. Keys are read on the Pi and never printed.
OUT=~/starship/memory/inbox/reply-timing.md
{
echo "# Reply timing ($(date '+%a %d %H:%M'))"
CLIP=$(ls -t ~/voice-data/home-mic/*-stt.wav 2>/dev/null | awk 'NR>0' | while read f; do s=$(stat -c %s "$f"); [ "$s" -gt 60000 ] && [ "$s" -lt 400000 ] && echo "$f" && break; done)
echo "clip: $CLIP ($(stat -c %s "$CLIP" 2>/dev/null) bytes)"
~/wyoming-satellite/.venv/bin/python3 - "$CLIP" <<'PY'
import asyncio, sys, time, wave
from wyoming.client import AsyncTcpClient
from wyoming.audio import AudioStart, AudioChunk, AudioStop
from wyoming.asr import Transcribe, Transcript
async def go(path):
    if not path: print("no clip"); return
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
                if Transcript.is_type(e.type): print("whisper local run %d: %.2fs for %.1fs of audio -> %r" % (rnd, time.time() - t0, secs, Transcript.from_event(e).text[:50])); break
asyncio.run(go(sys.argv[1]))
PY
echo "## brain /ask x3"
for q in "what is the capital of France" "how tall is mount everest" "tell me a fun fact"; do /usr/bin/time -f "ask: %es" curl -s -m 40 -X POST -H 'Content-Type: application/json' -d "{\"format\":\"json\",\"text\":\"$q\",\"audio\":false,\"source\":\"home\"}" http://127.0.0.1:8099/ask -o /tmp/ask.out 2>&1 | tail -1; done
echo "## ElevenLabs voice timing (12 words)"
python3 - <<'PY'
import json, os, time, urllib.request
keys = {}
for l in open(os.path.expanduser("~/voice-data/keys.env")):
    if "=" in l: k, v = l.strip().split("=", 1); keys[k] = v.strip().strip('"')
key = next((v for k, v in keys.items() if "ELEVEN" in k.upper()), None)
vid = "nPczCjzI2devNBz1zQrb"
if not key: print("no eleven key"); raise SystemExit
for model in ("eleven_v4_turbo", "eleven_flash_v2_5", "eleven_turbo_v2_5"):
    for fmt in ("mp3_44100_64",):
        t0 = time.time()
        try:
            req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=%s&optimize_streaming_latency=3" % (vid, fmt), data=json.dumps({"text": "The capital of France is Paris, and it is lovely this time of year.", "model_id": model}).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
            n = len(urllib.request.urlopen(req, timeout=30).read()); print("%s: %.2fs, %d bytes" % (model, time.time() - t0, n))
        except Exception as e: print(model, "error", str(e)[:80])
PY
echo "## load"; uptime
} > "$OUT" 2>&1
echo done
