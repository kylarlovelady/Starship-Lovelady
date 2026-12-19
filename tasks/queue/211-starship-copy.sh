#!/bin/bash
# QUEUE-OK
# Make sure the web copy of the Starship page matches the repo (new rooms).
cmp ~/starship/index.html ~/crew-web/index.html && echo "already same" || { cp ~/starship/index.html ~/crew-web/index.html && echo "copied new index.html"; }
grep -c kalshiroom ~/crew-web/index.html
