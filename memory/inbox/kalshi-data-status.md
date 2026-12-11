# Kalshi data on the Pi (auto, counts only)

- history/rounds.jsonl: 6256 rows
- history/candles.jsonl: 6256 rows
- history/btc1m.jsonl: 317 rows
- snapshots.jsonl: 32557 rows, last written 2026-12-11 04:06
- sim_windows.jsonl: 233095 rows, last written 2026-12-11 04:02
- calls.jsonl: 2535 rows, last written 2026-12-11 02:37
- live_orders.jsonl: 61 rows, last written 2026-11-02 23:32
- per-second recordings: 40 day files, ticks-20261102.jsonl.gz to ticks-20261211.jsonl
- your real fills file: not available yet (needs the Kalshi key; see memory/kalshi-ai.md)
- market-data size: 4.4G; Pi disk: 194G free

Agents and Claude can use all of this: replay.py, hypothesis.py, lab.py, review.py read from these files.
