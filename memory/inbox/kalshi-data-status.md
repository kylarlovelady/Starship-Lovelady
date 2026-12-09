# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6072 rows
- history/candles.jsonl: 6072 rows
- history/btc1m.jsonl: 307 rows
- snapshots.jsonl: 31507 rows, last written 2026-12-09 04:12
- sim_windows.jsonl: 223783 rows, last written 2026-12-09 04:00
- calls.jsonl: 2452 rows, last written 2026-12-09 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 38 day files, ticks-20261102.jsonl.gz to ticks-20261209.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.2G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
