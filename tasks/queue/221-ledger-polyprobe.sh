#!/bin/bash
# QUEUE-OK
# Ledger run 9 (read-only, no keys, no trading): can the Pi reach Polymarket, and what do the BTC 5-minute and 15-minute up/down markets look like? Prints field names, outcomes, and the current price, bid and ask for each side. Slug pattern and endpoints come from dev.to bluewhale-quant-lab and docs.polymarket.com (stored copies read 2026-12-20); outcome field names are NOT CONFIRMED until this prints them.
timeout 120 python3 - <<'PY' 2>&1 | cut -c1-220
import json, time, urllib.request
def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": "starship-ledger/1.0"})
    return json.load(urllib.request.urlopen(r, timeout=12))
now = int(time.time())
for tf, dur in (("5m", 300), ("15m", 900)):
    slug = "btc-updown-%s-%d" % (tf, (now // dur) * dur)
    print("== %s slug %s (UTC now %d, %d s into the round)" % (tf, slug, now, now % dur))
    try:
        ev = get("https://gamma-api.polymarket.com/events?slug=" + slug)
    except Exception as e:
        print("gamma FAILED:", type(e).__name__, str(e)[:120]); continue
    print("events returned:", len(ev) if isinstance(ev, list) else type(ev).__name__)
    if not ev: continue
    e0 = ev[0]; print("event keys:", sorted(e0.keys())[:40])
    ms = e0.get("markets") or []
    print("markets:", len(ms))
    if not ms: continue
    m = ms[0]; print("market keys:", sorted(m.keys())[:60])
    for k in ("question", "outcomes", "outcomePrices", "endDate", "volume", "liquidity", "acceptingOrders"):
        print(" ", k, "=", str(m.get(k))[:120])
    ids = m.get("clobTokenIds")
    if isinstance(ids, str):
        try: ids = json.loads(ids)
        except ValueError: pass
    print("clobTokenIds:", [str(x)[:12] + "..." for x in (ids or [])])
    for i, t in enumerate(ids or []):
        try:
            p = get("https://clob.polymarket.com/price?token_id=%s&side=BUY" % t)
            b = get("https://clob.polymarket.com/book?token_id=%s" % t)
            bids, asks = b.get("bids") or [], b.get("asks") or []
            print(" token", i, "buy price", p.get("price"), "| bids", len(bids), "asks", len(asks), "| last bid", bids[-1] if bids else None, "last ask", asks[-1] if asks else None, "| last trade", b.get("last_trade_price"))
        except Exception as ex:
            print(" token", i, "clob FAILED:", type(ex).__name__, str(ex)[:100])
PY
