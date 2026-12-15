#!/bin/bash
# QUEUE-OK
# Read-only: which satellite log lines mark a wake-up (so the health check counts triggers correctly). Last 3 hours, mic spam removed.
OUT=~/starship/memory/inbox/wake-lines.md
{ echo "# satellite lines ($(date '+%a %d %H:%M'))"; journalctl -u hub-satellite --since "-3 hours" --no-pager 2>&1 | grep -v -E "Mic service|Connected to|Disconnected|Recording audio|Ready|Stopping|Started|Stopped|Deactivated|Consumed" | cut -c1-200 | tail -30; echo "## last debug clips"; ls -lt --time-style=+%H:%M:%S ~/voice-data/home-mic | head -6; } > "$OUT" 2>&1
echo done
