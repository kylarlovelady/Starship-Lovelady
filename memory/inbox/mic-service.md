# Mic service (Tue 15 09:16)
## run-hub.sh
#!/bin/bash
cd ~/wyoming-satellite
script/run \
--name 'main hub' \
--debug-recording-dir '/home/kylarlovelady/voice-data/home-mic' \
--uri 'tcp://127.0.0.1:10700' \
--mic-command '/home/kylarlovelady/hub-mic.py plughw:3,0' \
--snd-command 'aplay -D plughw:2,0 -r 22050 -c 1 -f S16_LE -t raw' \
--wake-uri 'tcp://127.0.0.1:10400' \
--wake-word-name 'hey_jarvis' \
--detect-command 'bash -c "echo idle > /tmp/hub-state"' \
--detection-command 'bash -c "pkill -x aplay; echo listening > /tmp/hub-state; curl -s -m 2 -X POST -d wake http://127.0.0.1:8080/event/wake > /dev/null"' \
--stt-stop-command 'bash -c "echo thinking > /tmp/hub-state"' \
--transcript-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/transcript > /dev/null"' \
--synthesize-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/synthesize > /dev/null"' \
--tts-start-command 'bash -c "echo speaking > /tmp/hub-state"' \
--tts-stop-command 'bash -c "echo idle > /tmp/hub-state; curl -s -m 2 -X POST -d done http://127.0.0.1:8080/event/done > /dev/null"' \
--error-command 'bash -c "echo idle > /tmp/hub-state"'
## hub-mic.py head
#!/usr/bin/env python3
import sys, os, subprocess, signal
M = "/home/kylarlovelady/hub-dashboard/muted"
p = subprocess.Popen(["arecord", "-D", sys.argv[1], "-r", "16000", "-c", "1", "-f", "S16_LE", "-t", "raw"],
                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
def stop(*a):
    p.terminate()
    sys.exit(0)
signal.signal(signal.SIGTERM, stop)
w = sys.stdout.buffer
try:
    while True:
        d = p.stdout.read(2048)
        if not d:
            break
        w.write(bytes(len(d)) if os.path.exists(M) else d)
        w.flush()
except BrokenPipeError:
finally:
    p.terminate()
## listeners
LISTEN 0      5                                     0.0.0.0:8098       0.0.0.0:*    users:(("python3",pid=1970,fd=5)) 
LISTEN 0      5                             100.105.140.126:8097       0.0.0.0:*    users:(("python3",pid=2095,fd=3)) 
LISTEN 0      100                                 127.0.0.1:10700      0.0.0.0:*    users:(("python3",pid=6256,fd=13))
## hub-* units
  UNIT                  LOAD   ACTIVE   SUB     DESCRIPTION
  hub-backup.service    loaded inactive dead    Weekly Pi backup (local)
  hub-dashboard.service loaded active   running Hub dashboard server
  hub-devices.service   loaded active   running Hub new-device alerts
  hub-janitor.service   loaded inactive dead    Janitor weekly report (moves nothing)
  hub-kdp.service       loaded active   running KDP Studio
  hub-lights.service    loaded active   running Hub status lights and fan
  hub-memlog.service    loaded active   running Hub conversation logger
  hub-memsum.service    loaded inactive dead    Hub nightly memory summary
  hub-oled.service      loaded active   running Hub OLED screen
  hub-outage.service    loaded active   running Hub internet outage logger
  hub-satellite.service loaded active   running Wyoming satellite (main hub)
  hub-voice.service     loaded active   running Hub voice recognition (clips are deleted right after use)
  hub-watchdog.service  loaded active   running Hub self-healing watchdog
  hub-backup.timer      loaded active   waiting Weekly Pi backup, Sundays 3:30 AM
  hub-janitor.timer     loaded active   waiting Janitor weekly report
  hub-memsum.timer      loaded active   waiting Run the hub memory summary every night

Legend: LOAD   → Reflects whether the unit definition was properly loaded.
        ACTIVE → The high-level unit activation state, i.e. generalization of SUB.
        SUB    → The low-level unit activation state, values depend on unit type.

16 loaded units listed.
To show all installed unit files use 'systemctl list-unit-files'.
## processes with mic/arecord
kylarlo+     768  0.0  0.1 219488  8864 ?        SNsl Nov18  17:52 /home/kylarlovelady/hub-voice/.venv/bin/python /home/kylarlovelady/hub-voice/voiced.py daemon
kylarlo+    6236  0.0  0.0  21792  5616 ?        S    Nov18   0:00 python3 script/run --name main hub --debug-recording-dir /home/kylarlovelady/voice-data/home-mic --uri tcp://127.0.0.1:10700 --mic-co
kylarlo+    6256  0.0  0.2  45216 18800 ?        S    Nov18  33:09 /home/kylarlovelady/wyoming-satellite/.venv/bin/python3 -m wyoming_satellite --name main hub --debug-recording-dir /home/kylarlovelad
## units that mention mic
## mic log
-- No entries --
## playback
by-id
by-path
controlC0
controlC1
controlC2
pcmC0D0p
pcmC1D0p
pcmC2D0c
seq
timer
plughw:CARD=vc4hdmi0,DEV=0
plughw:CARD=vc4hdmi1,DEV=0
