#!/bin/bash
# QUEUE-OK
# Read-only: full ElevenLabs TTS error text, and which voices/languages the ElevenLabs entry and the Assist pipeline use (names only, no keys).
OUT=~/starship/memory/inbox/tts-error.md
{
echo "# TTS error ($(date '+%a %d %H:%M'))"
journalctl -u hub-satellite --since "09:50" --no-pager 2>&1 | grep -m2 "does not support" | cut -c60-900
python3 - <<'PY'
import json, os
c = os.path.expanduser("~/homeassistant/.storage/")
def load(n):
    try: return json.load(open(c + n))["data"]
    except Exception as e: return {"err": str(e)}
p = load("assist_pipeline.pipelines")
for x in p.get("items", []): print("pipeline:", {k: x.get(k) for k in ("name","conversation_engine","stt_engine","stt_language","tts_engine","tts_language","tts_voice","wake_word_entity","language")})
print("preferred:", p.get("preferred_item"))
for e in load("core.config_entries").get("entries", []):
    if e["domain"] == "elevenlabs": print("elevenlabs options:", {k: v for k, v in e.get("options", {}).items() if "key" not in k.lower()})
PY
} > "$OUT" 2>&1
echo done
