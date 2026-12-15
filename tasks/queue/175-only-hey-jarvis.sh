#!/bin/bash
# QUEUE-OK
# Kylar 2026-12-15 10:37: it must respond ONLY to "Hey Jarvis". Recreate the openwakeword container with the hey_jarvis model preloaded (was alexa), threshold 0.9, and trigger-level 3 (the word must be detected on 3 frames in a row, which filters short TV blips). Satellite already asks only for hey_jarvis. Restores the old container if the new one fails.
run_with() { docker rm -f openwakeword >/dev/null 2>&1; docker run -d --name openwakeword --restart unless-stopped -p 127.0.0.1:10400:10400 rhasspy/wyoming-openwakeword --uri tcp://0.0.0.0:10400 --preload-model "$1" --trigger-level "$2" --threshold 0.9 >/dev/null 2>&1; sleep 8; ss -ltn | grep -q ':10400 '; }
if run_with hey_jarvis 3; then echo "wake container up: hey_jarvis, trigger-level 3, threshold 0.9"; python3 -c "
import json,time,os
open(os.path.expanduser('~/voice-data/tune-log.jsonl'),'a').write(json.dumps({'t':time.time(),'from':'0.9','to':'0.9 + hey_jarvis only + trigger-level 3','why':'Kylar: only Hey Jarvis; TV false triggers'})+chr(10))"
  pkill -f wyoming_satellite; sleep 12; systemctl is-active hub-satellite
else echo "FAILED, restoring"; run_with alexa 1 && echo restored; fi
docker inspect openwakeword --format '{{join .Args " "}}'
