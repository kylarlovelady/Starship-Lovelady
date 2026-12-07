# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5880 rows
- history/candles.jsonl: 5880 rows
- history/btc1m.jsonl: 298 rows
- snapshots.jsonl: 30412 rows, last written 2026-12-07 04:07
- sim_windows.jsonl: 213319 rows, last written 2026-12-07 03:24
- calls.jsonl: 2361 rows, last written 2026-12-07 03:24
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 36 day files, ticks-20261102.jsonl.gz to ticks-20261207.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.0G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
