#!/bin/bash
# QUEUE-OK
# Echo run 12: read-only. If a kiwix-serve answers on localhost 8089 or 8080, print the raw /catalog and /suggest responses so wiki_lookup key names can be confirmed. Installs nothing.
OUT=~/starship/memory/inbox/kiwix-probe.md
{
echo "# Kiwix probe (Echo queue 226, $(date '+%Y-%m-%d %H:%M'))"
found=0
for port in 8089 8080; do
  if curl -s -m 3 -o /dev/null "http://127.0.0.1:$port/catalog/v2/entries?count=1"; then
    found=1; echo "## kiwix answers on $port"
    echo '### /catalog/v2/entries (first 1500 chars)'
    curl -s -m 5 "http://127.0.0.1:$port/catalog/v2/entries?count=3" | head -c 1500; echo
    book=$(curl -s -m 5 "http://127.0.0.1:$port/catalog/v2/entries?count=1" | grep -o 'content/[^"/]*' | head -1 | cut -d/ -f2)
    echo "book guess: ${book:-none}"
    if [ -n "$book" ]; then
      echo '### /suggest?term=moon'; curl -s -m 5 "http://127.0.0.1:$port/suggest?content=$book&term=moon&count=3" | head -c 1200; echo
      echo '### /search?pattern=moon&format=xml'; curl -s -m 5 "http://127.0.0.1:$port/search?pattern=moon&books.name=$book&pageLength=2&format=xml" | head -c 1200; echo
    fi
  fi
done
[ $found = 0 ] && echo "no kiwix-serve answering on 8089 or 8080 (not installed yet)"
} > "$OUT" 2>&1
echo done
