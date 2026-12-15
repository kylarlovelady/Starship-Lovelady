#!/bin/bash
# QUEUE-OK
# Kylar 2026-12-15: TV is on, nobody talks to Jarvis, so every wake-up is false. (1) raise the wake word threshold 0.8 -> 0.9 (tool allows up to 0.92); (2) run the new voice health check once and show it.
bash ~/starship/tasks/jarvis_tune.sh 0.9 "TV on, nobody talking: 10:25 false wake-up and it even answered" 2>&1 | tail -4
python3 ~/starship/tasks/jarvis_watch.py
sleep 2; cat ~/starship/memory/inbox/voice-health.md
