#!/bin/bash
# QUEUE-OK
# Echo 2026-12-19 run 5: read-only. Is clip length = speech + wait for slow local Whisper? (a) when the satellite stops streaming, (b) which cloud STT entities HA has and whether they load, (c) recent satellite log timing. Prints no keys: config entries show domain/title/state flags only.
OUT=~/starship/memory/inbox/clip-length-cause.md
{
echo "# Clip length cause + cloud STT options ($(date '+%a %d %H:%M'))"
echo "## (a) satellite code: where streaming stops (line numbers)"
grep -n -E "is_streaming|Transcript|VoiceStopped|debug_recording" ~/wyoming-satellite/wyoming_satellite/satellite.py 2>&1 | head -40
echo "## (b1) STT entities in the HA registry (entity, platform, disabled flag)"
docker exec homeassistant python3 - <<'PY' 2>&1 | head -30
import json
d = json.load(open('/config/.storage/core.entity_registry'))
for e in d['data']['entities']:
    if e['entity_id'].startswith('stt.'):
        print(e['entity_id'], e.get('platform'), 'disabled=%s' % e.get('disabled_by'), 'config_entry=%s' % ('yes' if e.get('config_entry_id') else 'no'))
PY
echo "## (b2) config entries for those platforms (domain, title, disabled; nothing from data/options)"
docker exec homeassistant python3 - <<'PY' 2>&1 | head -30
import json
d = json.load(open('/config/.storage/core.config_entries'))
for e in d['data']['entries']:
    if any(k in e['domain'].lower() for k in ('whisper','openai','elevenlabs','stt','faster')):
        print(e['domain'], '|', e.get('title'), '| disabled_by=%s' % e.get('disabled_by'), '| source=%s' % e.get('source'))
PY
echo "## (b3) custom components installed"
ls ~/homeassistant/custom_components 2>&1 | head -20
echo "## (b4) HA log: STT / whisper / openai / elevenlabs problems, last 20"
grep -i -E "stt|whisper|openai|elevenlabs|transcri" ~/homeassistant/home-assistant.log 2>/dev/null | grep -i -E "error|warn|fail|timeout" | tail -20 | cut -c1-260
echo "## (c) satellite log, recent stream/transcript lines (last 25)"
journalctl -u hub-satellite --since "2 days ago" --no-pager 2>/dev/null | grep -i -E "stream|transcript|stt|timeout" | tail -25 | cut -c1-220
echo "(done)"
} > "$OUT" 2>&1
echo done
