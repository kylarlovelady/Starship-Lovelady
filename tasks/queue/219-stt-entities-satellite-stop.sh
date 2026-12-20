#!/bin/bash
# QUEUE-OK
# Echo 2026-12-20 run 6: read-only. Fixes queue 217 parts b1/b2 (docker exec needed -i for the heredoc, so they printed nothing) and prints the satellite code that decides when mic streaming stops.
OUT=~/starship/memory/inbox/stt-entities.md
SAT=~/wyoming-satellite/wyoming_satellite/satellite.py
{
echo "# STT entities + when the satellite stops streaming ($(date '+%a %d %H:%M'))"
echo "## (b1) STT entities in the HA registry"
docker exec -i homeassistant python3 - <<'PY' 2>&1 | head -30
import json
d = json.load(open('/config/.storage/core.entity_registry'))
for e in d['data']['entities']:
    if e['entity_id'].startswith('stt.'):
        print(e['entity_id'], e.get('platform'), 'disabled=%s' % e.get('disabled_by'))
PY
echo "## (b2) config entries (domain, title, disabled, no data/options)"
docker exec -i homeassistant python3 - <<'PY' 2>&1 | head -30
import json
d = json.load(open('/config/.storage/core.config_entries'))
for e in d['data']['entries']:
    if any(k in e['domain'].lower() for k in ('whisper','openai','elevenlabs','stt','faster','wyoming')):
        print(e['domain'], '|', e.get('title'), '| disabled_by=%s' % e.get('disabled_by'))
PY
echo "## (b5) pipelines: names and stt_engine only"
docker exec -i homeassistant python3 - <<'PY' 2>&1 | head -20
import json
d = json.load(open('/config/.storage/assist_pipeline.pipelines'))
for p in d['data']['items']:
    print(p.get('name'), '| stt_engine=%s' % p.get('stt_engine'), '| stt_language=%s' % p.get('stt_language'))
PY
echo "## (a1) satellite.py lines 285-300 (server events)"
sed -n 285,300p "$SAT" 2>&1
echo "## (a2) satellite.py lines 1000-1050 (transcript/stream stop)"
sed -n 1000,1050p "$SAT" 2>&1
echo "## (a3) satellite.py lines 1236-1260"
sed -n 1236,1260p "$SAT" 2>&1
echo "## (c) satellite service flags (names only)"
grep -o -E "\-\-[a-z-]+" ~/wyoming-satellite/run-hub.sh 2>/dev/null | sort -u | tr '\n' ' '
echo
echo "(done)"
} > "$OUT" 2>&1
echo done
