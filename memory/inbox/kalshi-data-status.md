# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5592 rows
- history/candles.jsonl: 5592 rows
- history/btc1m.jsonl: 283 rows
- snapshots.jsonl: 28677 rows, last written 2026-12-04 04:12
- sim_windows.jsonl: 198151 rows, last written 2026-12-04 04:08
- calls.jsonl: 2225 rows, last written 2026-12-04 04:08
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 33 day files, ticks-20261102.jsonl.gz to ticks-20261204.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.8G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
