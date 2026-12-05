# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 5688 rows
- history/candles.jsonl: 5688 rows
- history/btc1m.jsonl: 288 rows
- snapshots.jsonl: 29272 rows, last written 2026-12-05 04:12
- sim_windows.jsonl: 203239 rows, last written 2026-12-05 04:00
- calls.jsonl: 2273 rows, last written 2026-12-05 04:00
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 34 day files, ticks-20261102.jsonl.gz to ticks-20261205.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 3.9G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
