# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5408 rows
- history/candles.jsonl: 5408 rows
- history/btc1m.jsonl: 274 rows
- snapshots.jsonl: 27452 rows, last written 2026-12-02 04:07
- sim_windows.jsonl: 187207 rows, last written 2026-12-02 03:52
- calls.jsonl: 2127 rows, last written 2026-12-02 03:52
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 31 day files, ticks-20261102.jsonl.gz to ticks-20261202.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.6G; Pi disk: 195G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
