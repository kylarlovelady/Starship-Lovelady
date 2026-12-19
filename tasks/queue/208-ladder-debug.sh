#!/bin/bash
# QUEUE-OK
# Why did the ladder backtest replay 0 rounds? Look at the shape of the recorded data.
cd ~/market-data; ls ticks-* | head -3; ls ticks-* | wc -l; ls -la history/rounds.jsonl
python3 - <<'PY'
import glob,json
fs=sorted(glob.glob('ticks-*.jsonl'));print('files',len(fs))
f=fs[-1];n=0;ks=set();ex=None;with_bid=0;tks=set()
for l in open(f):
    n+=1
    try:x=json.loads(l)
    except Exception:continue
    k=x.get('k') or {}
    ks.update(k.keys())
    if k.get('yes_bid_dollars'): with_bid+=1; tks.add(k.get('ticker'))
    ex=ex or x
print(f,'rows',n,'with yes_bid_dollars',with_bid,'tickers',len(tks))
print('keys',sorted(ks)[:30]);print(json.dumps(ex)[:500])
r=[json.loads(l) for l in open('history/rounds.jsonl')][-3:];print(r)
PY
