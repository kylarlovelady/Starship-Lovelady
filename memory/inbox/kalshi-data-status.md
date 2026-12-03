# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5496 rows
- history/candles.jsonl: 5496 rows
- history/btc1m.jsonl: 279 rows
- snapshots.jsonl: 28061 rows, last written 2026-12-03 04:13
- sim_windows.jsonl: 192295 rows, last written 2026-12-03 02:08
- calls.jsonl: 2174 rows, last written 2026-12-03 02:09
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 32 day files, ticks-20261102.jsonl.gz to ticks-20261203.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.6G; Pi disk: 195G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
