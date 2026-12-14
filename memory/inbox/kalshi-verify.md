# Kalshi verify (queue 141, Sun 13 19:49)
```
repo head on the Pi: b1b8081 Queue 141: verify Kalshi agent after 12-13 fixes
marker: # v11.0 restart: found the old entry filters were blocking the mult25 and candle tests; RA
collector processes:
   2095 Wed Nov 18 11:18:03 2026 /usr/bin/python3 /home/kylarlovelady/starship/markets/collector.py
--- service log, errors in last 300 lines:
/home/kylarlovelady/market-data/alerts.log
/home/kylarlovelady/market-data/kalshi_sync.log
/home/kylarlovelady/market-data/lab.log
/home/kylarlovelady/market-data/series_catalog.log
/home/kylarlovelady/market-data/supervisor.log
--- newest tick row: 1 s old
keys: ['cbbook', 'err', 'flow', 'funding', 'k', 'ks', 'kt', 'left', 'liq', 'liq2', 'lsr', 'mode', 'ob', 'oi', 'oi2', 'p_model', 'px', 'score', 'sig', 't', 'tape', 'x']
tape exchanges: ['bst', 'der', 'krf', 'okxp', 'okxs'] | liq2: {'long_usd': 360262, 'short_usd': 0} | oi2: {'okx_usdt_oi': 1554048639, 'hl_oi': 2014888752, 'hl_fund': -4.707e-07, 'hl_prem': -0.000396174} | lsr: {'lsr': 2.14}
last 4 rows, rows containing each tape exchange: {'okxp': 4, 'okxs': 2, 'bfx': 2, 'krf': 4, 'der': 4, 'bst': 4}; rows with liq2: 4
--- wallet rows (BUY/SELL/SKIP) in the last 120000 rows:
  ('v_engulf100', 'BUY') 1
  ('v_engulf100', 'SKIP') 12
  ('v_hold_s100_wkend', 'BUY') 39
  ('v_hold_s100_wkend', 'SKIP') 1231
  ('v_mom3_100', 'BUY') 1
  ('v_mom3_100', 'SKIP') 7
  ('v_mult25', 'SKIP') 4797
  last row for v_engulf100: 317 min ago
  last row for v_hold_s100_wkend: 200 min ago
  last row for v_mom3_100: 734 min ago
  last row for v_mult25: 227 min ago
--- rounds in history/rounds.jsonl last 24h: 0 (96 expected). Per hour: {}
```
