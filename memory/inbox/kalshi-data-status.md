# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5784 rows
- history/candles.jsonl: 5784 rows
- history/btc1m.jsonl: 293 rows
- snapshots.jsonl: 29850 rows, last written 2026-12-06 04:14
- sim_windows.jsonl: 208231 rows, last written 2026-12-06 03:22
- calls.jsonl: 2318 rows, last written 2026-12-06 03:22
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 35 day files, ticks-20261102.jsonl.gz to ticks-20261206.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.0G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
