# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 7016 rows
- history/candles.jsonl: 7016 rows
- history/btc1m.jsonl: 355 rows
- snapshots.jsonl: 36387 rows, last written 2026-12-19 04:07
- sim_windows.jsonl: 278311 rows, last written 2026-12-19 03:48
- calls.jsonl: 2878 rows, last written 2026-12-19 03:48
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 48 day files, ticks-20261102.jsonl.gz to ticks-20261219.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 5.1G; Pi disk: 192G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
