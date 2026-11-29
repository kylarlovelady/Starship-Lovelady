# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5120 rows
- history/candles.jsonl: 5120 rows
- history/btc1m.jsonl: 259 rows
- snapshots.jsonl: 25547 rows, last written 2026-11-29 04:13
- sim_windows.jsonl: 169831 rows, last written 2026-11-29 03:48
- calls.jsonl: 1966 rows, last written 2026-11-29 03:48
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 28 day files, ticks-20261102.jsonl.gz to ticks-20261129.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.3G; Pi disk: 195G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
