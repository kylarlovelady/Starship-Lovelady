#!/usr/bin/env python3
"""READ-ONLY probe: which Kalshi 15-minute markets exist outside crypto (gold, silver, WTI oil, ...)? For each: series ticker, title, open round (strike, bid/ask, volume), settled rounds in the last 7 days,
which hours of the day (New York clock) and weekdays have rounds, and how often the favourite 5 minutes out won. Uses only Kalshi's public API. Places no orders.
   python3 commodity_probe.py  -> prints a report"""
import collections, json, os, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backfill as B
BASE = B.BASE
NY = ZoneInfo("America/New_York")

def main():
    found = {}
    for cat in ("Commodities", "Financials", "Economics", "Metals", "Energy", "Climate and Weather", "Science and Technology"):
        try:
            d = B._get(BASE + "/series?category=" + cat.replace(" ", "%20"))
        except Exception as e:
            print("category %s: %s" % (cat, str(e)[:80])); continue
        n = 0
        for x in (d.get("series") or []):
            t = x.get("ticker", ""); title = x.get("title", "")
            if "15M" in t.upper() or "15 min" in title.lower() or "15-min" in title.lower() or x.get("frequency") in ("fifteen_min",):
                found[t] = (cat, title, x.get("frequency")); n += 1; print("   found", t, "|", title[:60])
        print("category %-24s %3d series, %d are 15-minute" % (cat, len(d.get("series") or []), n))
    # also look for likely tickers directly
    for t in ("KXGOLD15M", "KXSILVER15M", "KXWTI15M", "KXWTIOIL15M", "KXOIL15M", "KXBRENT15M", "KXCOPPER15M", "KXNATGAS15M", "KXXAU15M", "KXXAG15M", "KXWTI15", "KXGOLD", "KXSILVER"):
        if t not in found:
            try:
                d = B._get(BASE + "/markets?series_ticker=%s&limit=1" % t)
                if d.get("markets"): found[t] = ("direct", d["markets"][0].get("title", ""), None)
            except Exception:
                pass
    print("\n15-minute series found: %d" % len(found))
    for t, (cat, title, fr) in sorted(found.items()):
        if t.startswith("KXBTC") or t.startswith("KXETH") or t.startswith("KXSOL") or t.startswith("KXXRP") or t.startswith("KXDOGE"): continue
        print("\n== %s  (%s | %s)" % (t, cat, title))
        try:
            d = B._get(BASE + "/markets?series_ticker=%s&status=open&limit=2" % t)
            for m in d.get("markets", [])[:1]:
                print("   open round: %s  strike %s  bid/ask %s/%s  volume %s  open interest %s  closes %s" % (m["ticker"], m.get("floor_strike") or m.get("cap_strike"), m.get("yes_bid_dollars"), m.get("yes_ask_dollars"), m.get("volume_fp") or m.get("volume"), m.get("open_interest_fp") or m.get("open_interest"), m.get("close_time")))
            if not d.get("markets"): print("   no open round right now")
        except Exception as e:
            print("   open fetch failed:", str(e)[:80])
        try:
            cutoff = int(time.time() - 7 * 86400); rows = []; cur = None
            while len(rows) < 1500:
                d = B._get(BASE + "/markets?series_ticker=%s&status=settled&limit=1000&min_close_ts=%d" % (t, cutoff) + ("&cursor=" + cur if cur else ""))
                rows += d.get("markets", []); cur = d.get("cursor")
                if not cur or not d.get("markets"): break
            print("   settled rounds in the last 7 days: %d" % len(rows))
            if rows:
                hrs = collections.Counter(); wk = collections.Counter(); vol = []; yes = 0
                for m in rows:
                    ct = B._epoch(m["close_time"]); dt = datetime.fromtimestamp(ct, NY)
                    hrs[dt.hour] += 1; wk[dt.strftime("%a")] += 1; yes += 1 if m.get("result") == "yes" else 0
                    try: vol.append(float(m.get("volume_fp") or m.get("volume") or 0))
                    except Exception: pass
                vol.sort()
                print("   rounds by New York hour:", dict(sorted(hrs.items())))
                print("   rounds by weekday:", dict(wk), "| YES won %.0f%%" % (100.0 * yes / len(rows)))
                if vol: print("   volume per round: median %.0f, 90th pct %.0f, max %.0f" % (vol[len(vol) // 2], vol[int(len(vol) * 0.9)], vol[-1]))
                print("   sample:", {k: rows[0].get(k) for k in ("ticker", "result", "floor_strike", "expiration_value", "close_time")})
        except Exception as e:
            print("   settled fetch failed:", str(e)[:100])

if __name__ == "__main__":
    main()
