#!/bin/bash
# QUEUE-OK
# Read-only: is the ElevenLabs integration loaded? HA log lines about it, and the tts entities that exist (names only).
OUT=~/starship/memory/inbox/elevenlabs-state.md
{
echo "# ElevenLabs state ($(date '+%a %d %H:%M'))"
echo "## HA log mentioning elevenlabs (last 3 days)"; docker logs --since 72h homeassistant 2>&1 | grep -i eleven | tail -20 | cut -c1-260
echo "## tts entities"; python3 - <<'PY'
import json, os
c = os.path.expanduser("~/homeassistant/.storage/")
d = json.load(open(c + "core.entity_registry"))["data"]["entities"]
for e in d:
    if e["entity_id"].startswith(("tts.", "stt.", "conversation.")) or e.get("platform") == "elevenlabs": print(e["entity_id"], "|", e.get("platform"), "| disabled:", e.get("disabled_by"))
ce = json.load(open(c + "core.config_entries"))["data"]["entries"]
for e in ce:
    if e["domain"] in ("elevenlabs", "openai_conversation"): print(e["domain"], "state:", e.get("state"), "reason:", e.get("reason"), "disabled:", e.get("disabled_by"))
PY
} > "$OUT" 2>&1
echo done
