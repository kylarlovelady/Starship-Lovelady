#!/bin/bash
# QUEUE-OK
# Read-only timing of each step of a Jarvis reply, so we know where the delay is: (1) speech-to-text on a real recent clip (local Whisper), (2) the brain (/ask, the same call the speaker uses), (3) the brain plus the ElevenLabs voice (audio on).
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
echo "## brain /ask with audio (includes the ElevenLabs voice, same call the phone uses)"
for q in "what is the capital of France" "tell me a fun fact"; do /usr/bin/time -f "ask+voice: %es" curl -s -m 40 -X POST -H 'Content-Type: application/json' -d "{\"format\":\"json\",\"text\":\"$q\",\"audio\":true,\"source\":\"home\"}" http://127.0.0.1:8099/ask -o /tmp/ask2.out 2>&1 | tail -1; done
python3 -c "
import json; d=json.load(open('/tmp/ask2.out')); print({k:(v if not isinstance(v,(str,list,dict)) or len(str(v))<200 else str(v)[:120]) for k,v in d.items() if k!='audio_b64'})" 2>&1 | head -3
echo "## load"; uptime
} > "$OUT" 2>&1
echo done
