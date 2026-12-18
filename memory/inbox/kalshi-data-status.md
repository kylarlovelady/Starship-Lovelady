# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6920 rows
- history/candles.jsonl: 6920 rows
- history/btc1m.jsonl: 351 rows
- snapshots.jsonl: 35936 rows, last written 2026-12-18 04:13
- sim_windows.jsonl: 272906 rows, last written 2026-12-18 04:00
- calls.jsonl: 2840 rows, last written 2026-12-18 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 47 day files, ticks-20261102.jsonl.gz to ticks-20261218.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 5.0G; Pi disk: 192G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
