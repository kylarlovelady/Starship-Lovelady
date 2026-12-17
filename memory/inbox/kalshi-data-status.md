# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6824 rows
- history/candles.jsonl: 6824 rows
- history/btc1m.jsonl: 346 rows
- snapshots.jsonl: 35482 rows, last written 2026-12-17 04:06
- sim_windows.jsonl: 268191 rows, last written 2026-12-17 02:13
- calls.jsonl: 2804 rows, last written 2026-12-17 01:45
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 46 day files, ticks-20261102.jsonl.gz to ticks-20261217.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.9G; Pi disk: 192G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
