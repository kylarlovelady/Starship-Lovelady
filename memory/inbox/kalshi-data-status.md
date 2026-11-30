# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5216 rows
- history/candles.jsonl: 5216 rows
- history/btc1m.jsonl: 264 rows
- snapshots.jsonl: 26202 rows, last written 2026-11-30 04:12
- sim_windows.jsonl: 175687 rows, last written 2026-11-30 04:00
- calls.jsonl: 2019 rows, last written 2026-11-30 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 29 day files, ticks-20261102.jsonl.gz to ticks-20261130.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.4G; Pi disk: 195G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
