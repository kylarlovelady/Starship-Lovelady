#!/usr/bin/env python3
"""READ-ONLY recorder of EVERY Kalshi 15-minute market at once (Ledger, 2026-12-21). Places no orders, uses no keys, public API only.
Why: Kylar has seen the crypto, gold, silver and oil 15-minute markets follow each other. To test who leads, we need best bid and ask for all of them
on the same clock. Output: ~/market-data/multi15.jsonl, one line per market per pass:
  {"t": epoch, "s": series, "tk": ticker, "close": close_epoch, "strike": x, "bid": yes_bid_cents, "ask": yes_ask_cents, "bs": bid_size, "as": ask_size}
Best bid = highest YES bid; YES ask = 100 - highest NO bid (same rule collector._fq_book uses). Rounds with an empty side are logged with None.
Polite: markets re-listed every 30 s per series (or once the round has closed), order book depth=1 once per pass, default pass every 3 s
(about 4 requests a second for 11 series). Series that return no open market are counted and skipped, so a wrong ticker just stays silent.
Run:  python3 multi15_recorder.py [--secs 240] [--every 3] [--out FILE]      (--secs 0 = run until stopped)
Probe (queue-safe, ends by itself): tasks/queue/225-ledger-multi15probe.sh. Not started as a service; see crew/kalshi.md.
Test: KALSHI_BASE=http://127.0.0.1:PORT/trade-api/v2 points it at a fake server."""
import json, os, sys, time, urllib.request, urllib.error

BASE = os.environ.get("KALSHI_BASE", "https://api.elections.kalshi.com/trade-api/v2")
SERIES = ("KXBTC15M", "KXETH15M", "KXSOL15M", "KXXRP15M", "KXDOGE15M", "KXGOLD15M", "KXSILVER15M",
          "KXPLATINUM15M", "KXPALLADIUM15M", "KXWTI15M", "KXBRENT15M")
OUT = os.path.expanduser("~/market-data/multi15.jsonl")


def get(path, tries=2):
    for i in range(tries):
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": "starship-ledger/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=8) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(2 * (i + 1)); continue
            return None
        except Exception:
            time.sleep(0.5)
    return None


def epoch(s):
    from datetime import datetime, timezone
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc).timestamp()
    except Exception:
        return None


def to_cents(v):
    v = float(v)
    return v * 100 if v <= 1.0 else v


def top(rows):
    """highest price and its size from [[price, size], ...] (price in dollars or cents)."""
    best = None
    for r in rows or []:
        try:
            p = to_cents(r[0]); sz = float(r[1])
        except Exception:
            continue
        if sz > 0 and (best is None or p > best[0]):
            best = (round(p, 1), sz)
    return best


def book(tk):
    d = get("/markets/%s/orderbook?depth=1" % tk)
    if not d:
        return None
    ob = d.get("orderbook_fp") or d.get("orderbook") or d
    y = top(ob.get("yes_dollars") or ob.get("yes"))
    n = top(ob.get("no_dollars") or ob.get("no"))
    return {"bid": y[0] if y else None, "bs": y[1] if y else None,
            "ask": round(100.0 - n[0], 1) if n else None, "as": n[1] if n else None}


def list_open(series):
    d = get("/markets?series_ticker=%s&status=open&limit=3" % series)
    out = []
    for m in (d or {}).get("markets", []):
        ce = epoch(m.get("close_time") or "")
        if ce:
            out.append((ce, m.get("ticker"), m.get("floor_strike")))
    out.sort()
    return out[0] if out else None


def main():
    a = sys.argv[1:]
    secs = float(a[a.index("--secs") + 1]) if "--secs" in a else 240.0
    every = float(a[a.index("--every") + 1]) if "--every" in a else 3.0
    out = a[a.index("--out") + 1] if "--out" in a else OUT
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    cur, listed, seen_empty = {}, {}, set()
    stop = time.time() + secs if secs > 0 else None
    rows = 0
    while stop is None or time.time() < stop:
        t0 = time.time()
        with open(out, "a") as f:
            for s in SERIES:
                c = cur.get(s)
                if c is None or t0 >= c[0] or t0 - listed.get(s, 0) > 30:
                    nc = list_open(s); listed[s] = t0
                    if nc is None:
                        cur.pop(s, None); seen_empty.add(s); continue
                    cur[s] = c = nc
                b = book(c[1])
                if not b:
                    continue
                f.write(json.dumps({"t": round(time.time(), 2), "s": s, "tk": c[1], "close": c[0], "strike": c[2], **b}) + "\n")
                rows += 1
        time.sleep(max(0.0, every - (time.time() - t0)))
    print("multi15: %d rows to %s; series with no open market: %s" % (rows, out, ",".join(sorted(seen_empty)) or "none"))


if __name__ == "__main__":
    main()
