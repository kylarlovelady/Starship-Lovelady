# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5976 rows
- history/candles.jsonl: 5976 rows
- history/btc1m.jsonl: 303 rows
- snapshots.jsonl: 30967 rows, last written 2026-12-08 04:12
- sim_windows.jsonl: 218695 rows, last written 2026-12-08 04:00
- calls.jsonl: 2408 rows, last written 2026-12-08 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 37 day files, ticks-20261102.jsonl.gz to ticks-20261208.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.1G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
