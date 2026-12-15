#!/bin/bash
# QUEUE-OK
# Read-only: what Home Assistant has right now (integrations, timer/alarm/Blink/thermostat entities, satellites, wake word). Prints names only, no keys. Output: memory/inbox/home-inventory.md
OUT=~/starship/memory/inbox/home-inventory.md
CFG=""; for c in ~/homeassistant /config /opt/homeassistant; do [ -d "$c/.storage" ] && CFG="$c" && break; done
{
echo "# Home inventory (queue 162, $(date '+%a %d %H:%M'))"
echo "config folder: ${CFG:-NOT FOUND}"
[ -n "$CFG" ] && python3 - "$CFG" <<'PY'
import json, sys, os
c = sys.argv[1] + "/.storage/"
def load(n):
    try: return json.load(open(c + n))["data"]
    except Exception as e: return None
ce = load("core.config_entries")
print("\n## Integrations set up")
for e in (ce or {}).get("entries", []): print("-", e.get("domain"), "|", e.get("title"), "|", e.get("state", ""))
er = load("core.entity_registry")
print("\n## Entities that matter (id only)")
keys = ("timer", "alarm", "blink", "camera", "climate", "thermostat", "assist_satellite", "wake_word", "media_player", "notify", "calendar", "input_datetime", "lock", "light.", "switch.")
ids = sorted(e["entity_id"] for e in (er or {}).get("entities", []) if any(k in e["entity_id"] for k in keys) and not e.get("disabled_by"))
print(len(ids), "entities"); print("\n".join(ids[:120]))
dv = load("core.device_registry")
print("\n## Devices")
for d in (dv or {}).get("devices", []): print("-", d.get("manufacturer"), "|", d.get("model"), "|", d.get("name_by_user") or d.get("name"))
PY
echo; echo "## HA version / container"; docker ps --format '{{.Names}} {{.Image}} {{.Status}}' 2>&1 | grep -i homeassistant
echo; echo "## Wyoming / satellite services"; systemctl list-units --type=service --all 2>/dev/null | grep -i -E "satellite|wyoming|jarvis" | cut -c1-110
echo; echo "## Timers/alarms code in the repo"; grep -rIl -i -E "alarm|timer" ~/starship/voice ~/starship/hub* 2>/dev/null | head -10
} > "$OUT" 2>&1
echo "wrote $OUT"
