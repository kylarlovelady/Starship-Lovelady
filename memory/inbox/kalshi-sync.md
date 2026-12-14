# Kalshi sync (queue 144, Sun 13 19:58)
```
--- tail kalshi_sync.log
  candles fetched for 50 rounds, 46 to go
   fetched 96 rounds, 0 still to do
3/3 Bitcoin minute prices ...
   new 5-hour blocks: 5
DONE: 6448 rounds with Kalshi prices saved. No problems.
-- your real fills
  12-13 00:30  yes  staked 191.04  pnl -269.90 (sold early)
  12-13 01:15  no   staked 143.76  pnl -150.40 (sold early)
THE AGENT'S live rounds (not yours): 4 rounds, -2.58 after fees
saved to ~/market-data/my_trades.json
-- daily digest for Claude and Jarvis (practice results only)
# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6448 rows
- history/candles.jsonl: 6448 rows
- history/btc1m.jsonl: 327 rows
- snapshots.jsonl: 33576 rows, last written 2026-12-13 04:14
- sim_windows.jsonl: 243261 rows, last written 2026-12-13 04:00
- calls.jsonl: 2625 rows, last written 2026-12-13 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 42 day files, ticks-20261102.jsonl.gz to ticks-20261213.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.6G; Pi disk: 193G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
--- error words in that log (last 2000 lines):
      4 502
      1 500
--- how fresh is the Kalshi part of the ticks (k.t / ks) over the last 400 rows
ticks read 223, with a usable Kalshi quote 223 (100%). k keys: ['close_time', 'floor_strike', 'last_price_dollars', 'ticker', 'volume_fp', 'yes_ask_dollars', 'yes_ask_size_fp', 'yes_bid_dollars', 'yes_bid_size_fp']
by hour (server clock): 19:100%
--- sync-related lines in collector.py:
683:            import kalshi_trade as kt
806:    age = now - cache.get("kalshi_t", 0)
889:        cache["kalshi_t"] = now
937:    sync = bool(kk_ and kk_.get("close_ep") and abs(kk_["close_ep"] - (win + WINDOW)) <= 5 and now - cache.get("kalshi_t", 0) <= 40
```
