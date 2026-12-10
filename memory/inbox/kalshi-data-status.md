# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6160 rows
- history/candles.jsonl: 6160 rows
- history/btc1m.jsonl: 312 rows
- snapshots.jsonl: 32037 rows, last written 2026-12-10 04:10
- sim_windows.jsonl: 228583 rows, last written 2026-12-10 01:36
- calls.jsonl: 2496 rows, last written 2026-12-10 01:36
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 39 day files, ticks-20261102.jsonl.gz to ticks-20261210.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.3G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
