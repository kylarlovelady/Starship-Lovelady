#!/bin/bash
# QUEUE-OK
# Echo run 7: changes nothing (writes and deletes one 256 MB temp file for a disk speed check). Can the Pi hold offline Wikipedia and a small local model? Prints facts only.
OUT=~/starship/memory/inbox/local-ai-capacity.md
{
echo "# Local AI capacity on the Pi (Echo queue 220, $(date '+%Y-%m-%d %H:%M'))"
echo "## Model and RAM"
tr -d '\0' < /proc/device-tree/model; echo
grep -E 'MemTotal|MemAvailable|SwapTotal' /proc/meminfo
echo "## CPU"
nproc; lscpu | grep -E 'Model name|Flags' | cut -c1-200
echo "## Disks (free space)"
df -h / /home 2>/dev/null
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT,MODEL 2>/dev/null
echo "## Already installed?"
for c in ollama llama-server llama-cli kiwix-serve docker; do printf '%s: ' "$c"; command -v $c || echo none; done
docker ps --format '{{.Names}} {{.Image}}' 2>/dev/null
ls -d ~/*.zim ~/kiwix ~/models 2>/dev/null || echo "no zim or models folder in home"
echo "## Hailo / accelerator"
lspci 2>/dev/null | grep -i -E 'hailo|accel' || echo "no hailo seen in lspci"
ls /dev/hailo* 2>/dev/null || echo "no /dev/hailo"
echo "## Disk speed (write 256 MB, then delete that one temp file)"
python3 - <<'PY'
import os,time
p=os.path.expanduser('~/.echo_speedtest.tmp')
b=os.urandom(1<<20)
t=time.time()
with open(p,'wb') as f:
    for _ in range(256): f.write(b)
    f.flush(); os.fsync(f.fileno())
print("write MB/s: %.0f" % (256/(time.time()-t)))
os.remove(p)
PY
} > "$OUT" 2>&1
echo done
