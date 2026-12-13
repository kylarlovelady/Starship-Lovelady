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
