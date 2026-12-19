# Alarm facts (Sat 19 05:22)
## alarmd health
{"ok": true, "items": 0, "ringing": false, "time": "2026-12-19T05:22:03.117777-06:00", "speaker": "plughw:CARD=V3,DEV=0", "log": ["12-15 10:55:25 added timer 1 11:15 AM today  main", "12-15 10:55:25 say 'set a timer for 20 minutes' -> True Timer set for 20 minutes.", "12-15 10:55:25 say 'cancel the timer' -> True Cancelled the timer.", "12-15 10:55:25 RINGING timer 0", "12-15 10:55:28 ring stopped", "12-15 10:55:30 ring ended 0", "12-15 14:33:53 say ' How was the stock market doing today?' -> False ", "12-16 09:35:58 say ' We hope you enjoy the food.  We hope you enjoy the food.' -> False "]}

## alarmd saved items
0 items
## clock
                Time zone: America/Chicago (CST, -0600)
System clock synchronized: yes
              NTP service: active
## speaker volume (card V3)
Simple mixer control 'PCM',0
  Capabilities: pvolume pswitch pswitch-joined
  Playback channels: Front Left - Front Right
  Limits: Playback 0 - 255
  Mono:
  Front Left: Playback 102 [40%] [on]
  Front Right: Playback 102 [40%] [on]
## last 12 home mic clips: size (bytes, 16 kHz mono 16-bit = 32000 per second) = seconds recorded per utterance
2346103853268268-stt.wav 999468 bytes = 31 s
2344564851572886-stt.wav 370732 bytes = 11 s
2344549888516030-stt.wav 370732 bytes = 11 s
2331630216514639-stt.wav 1595436 bytes = 49 s
2330853655552628-stt.wav 536620 bytes = 16 s
2330736215986430-stt.wav 282668 bytes = 8 s
2328935697950071-stt.wav 505900 bytes = 15 s
2328129555997638-stt.wav 1517612 bytes = 47 s
2325687895218270-stt.wav 540716 bytes = 16 s
1062511479214128-stt.wav 985132 bytes = 30 s
1061852366446027-stt.wav 29435948 bytes = 919 s
1054717665244520-stt.wav 2232364 bytes = 69 s
## satellite run flags (names only)
/home/kylarlovelady/wyoming-satellite/run-hub.sh:--mic-volume-multiplier 2.5 \
/home/kylarlovelady/wyoming-satellite/run-hub.sh:--wake-uri 'tcp://127.0.0.1:10400' \
/home/kylarlovelady/wyoming-satellite/run-hub.sh:--wake-word-name 'hey_jarvis' \
/home/kylarlovelady/wyoming-satellite/run-hub.sh:--detection-command 'bash -c "pkill -x aplay; echo listening > /tmp/hub-state; curl -s -m 2 -X POST -d wake http://127.0.0.1:8080/event/wake > /dev/null"' \
## load
 05:22:03 up 30 days, 18:04,  2 users,  load average: 3.51, 3.36, 2.99
