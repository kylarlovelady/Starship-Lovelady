# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6352 rows
- history/candles.jsonl: 6352 rows
- history/btc1m.jsonl: 322 rows
- snapshots.jsonl: 33072 rows, last written 2026-12-12 04:12
- sim_windows.jsonl: 237991 rows, last written 2026-12-12 04:08
- calls.jsonl: 2581 rows, last written 2026-12-12 04:08
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 41 day files, ticks-20261102.jsonl.gz to ticks-20261212.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.5G; Pi disk: 193G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
