# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5312 rows
- history/candles.jsonl: 5312 rows
- history/btc1m.jsonl: 269 rows
- snapshots.jsonl: 26841 rows, last written 2026-12-01 04:13
- sim_windows.jsonl: 181447 rows, last written 2026-12-01 04:00
- calls.jsonl: 2073 rows, last written 2026-12-01 03:36
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 30 day files, ticks-20261102.jsonl.gz to ticks-20261201.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.5G; Pi disk: 195G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
