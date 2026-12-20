#!/bin/bash
# QUEUE-OK
# Captain 2026-12-20: read-only. Why did the Pi drop off the network around Sat 6:30 pm Central and stay off? Shows what the net watchdog did, Wi-Fi and link state, and the log around the drop. Prints no keys.
OUT=~/starship/memory/inbox/why-network-dropped.md
{
echo "# Why the network dropped ($(date '+%a %d %H:%M'))"
echo "## uptime and links"; uptime; ip -br addr 2>&1 | head; nmcli -t -f DEVICE,TYPE,STATE,CONNECTION dev 2>&1 | head
echo "## net_watchdog.log, last 60 lines"; tail -60 /var/log/net_watchdog.log 2>&1
echo "## NetworkManager and tailscaled, Sat 17:30 to 20:00"
journalctl -u NetworkManager --since "2026-12-19 17:30" --until "2026-12-19 20:00" --no-pager 2>&1 | tail -40
journalctl -u tailscaled --since "2026-12-19 17:30" --until "2026-12-19 20:00" --no-pager 2>&1 | tail -20
echo "## kernel Wi-Fi lines since Sat 17:30"
journalctl -k --since "2026-12-19 17:30" --no-pager 2>&1 | grep -i -E "wlan|brcm|cfg80211|link|firmware|usb" | tail -30
echo "## wifi signal"; nmcli -f IN-USE,SSID,SIGNAL,CHAN dev wifi 2>&1 | head -8
} > "$OUT" 2>&1
echo done
