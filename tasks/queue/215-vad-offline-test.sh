#!/bin/bash
# QUEUE-OK
# Echo 2026-12-19: read-only offline test. Would a speech detector (Silero, same family HA/satellite use) see the tail of our recent clips as silence? Installs only into a throwaway venv ~/vad-test (not the satellite venv). Changes nothing else.
OUT=~/starship/memory/inbox/vad-offline.md
{
echo "# VAD offline test on recent home mic clips ($(date '+%a %d %H:%M'))"
echo "## which VAD does HA's assist_pipeline use (names only)"
docker exec homeassistant sh -c 'grep -rIl -i -E "silero|webrtc|micro_vad" /usr/src/homeassistant/homeassistant/components/assist_pipeline/ 2>/dev/null | head; pip list 2>/dev/null | grep -i -E "silero|webrtc|micro"' 2>&1 | head -10
echo "## how the HA container was started (for the security update; no env values printed)"
docker inspect homeassistant --format 'image={{.Config.Image}} restart={{.HostConfig.RestartPolicy.Name}} network={{.HostConfig.NetworkMode}} privileged={{.HostConfig.Privileged}} compose_project={{index .Config.Labels "com.docker.compose.project"}} compose_dir={{index .Config.Labels "com.docker.compose.project.working_dir"}}' 2>&1 | head -3
docker inspect homeassistant --format '{{range .Mounts}}mount {{.Source}} -> {{.Destination}}{{"\n"}}{{end}}' 2>&1 | head -10
docker images ghcr.io/home-assistant/home-assistant --format '{{.Tag}} {{.CreatedSince}}' 2>&1 | head -3
if [ ! -x ~/vad-test/bin/python ]; then python3 -m venv ~/vad-test 2>&1 | tail -1; ~/vad-test/bin/pip install -q pysilero-vad 2>&1 | tail -2; fi
echo "## per clip: length, when HA-style rules would end the command (0.7 s of quiet after speech), share of last 3 s still above 0.5"
~/vad-test/bin/python - <<'PY'
import glob, os, wave, array, math
from pysilero_vad import SileroVoiceActivityDetector as D
files = sorted(glob.glob(os.path.expanduser('~/voice-data/home-mic/*-stt.wav')), key=os.path.getmtime)[-10:]
for f in files:
    try:
        w = wave.open(f); sr = w.getframerate(); raw = w.readframes(w.getnframes()); w.close()
        if sr != 16000 or len(raw) < 32000*2: continue
        d = D(); cb = d.chunk_bytes(); step = d.chunk_samples()/16000.0
        probs = [d.process_chunk(raw[i:i+cb]) for i in range(0, len(raw)-cb+1, cb)]
        total = len(probs)*step
        # HA-style segmenter: start when >0.2 for 0.1 s, end after 0.7 s of <=0.5 once command >=1 s
        started=None; quiet=0.0; ended=None; t=0.0; sp=0.0
        for p in probs:
            t += step
            if started is None:
                sp = sp+step if p > 0.2 else 0.0
                if sp >= 0.1: started = t
            else:
                quiet = quiet+step if p <= 0.5 else 0.0
                if quiet >= 0.7 and t-started >= 1.0: ended = t; break
        n3 = max(1, int(3/step)); tail = probs[-n3:]
        hi = sum(1 for p in tail if p > 0.5)/len(tail)
        speech_frames = sum(1 for p in probs if p > 0.5)*step
        print(f"{os.path.basename(f)} clip={total:.0f}s speech_started={started and round(started,1)} would_end={ended and round(ended,1)} tail3s_above0.5={hi:.0%} total_speech={speech_frames:.1f}s")
    except Exception as e:
        print(os.path.basename(f), 'err', e)
PY
} > "$OUT" 2>&1
echo done
