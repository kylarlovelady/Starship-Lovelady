# Sim alive? (queue 146, Sun 13 20:04)
```
Sun_16:39 /home/kylarlovelady/market-data/calls.jsonl 1453940
Sun_16:39 /home/kylarlovelady/market-data/sim_windows.jsonl 36508283
Sun_20:03 /home/kylarlovelady/market-data/snapshots.jsonl 17174099
Sun_20:03 /home/kylarlovelady/market-data/state.json 501891
Sun_20:03 /home/kylarlovelady/market-data/trades.jsonl 1330147505
--- newest 6 trade rows:
Sun 20:03:42 mood SKIP DOWN your own recordings show buying at 60-70¢ has lost money after fees
Sun 20:03:42 v_edge10_s100 BUY UP Opening bet: it sees a real edge on UP (it thinks 54% up).
Sun 20:03:49 flow SKIP DOWN your own recordings show buying at 60-70¢ has lost money after fees
Sun 20:03:55 signals SKIP DOWN your own recordings show buying at 50-60¢ has lost money after fees
Sun 20:03:55 trend SKIP DOWN your own recordings show buying at 50-60¢ has lost money after fees
Sun 20:03:55 v_x12512272 SKIP DOWN your own recordings show buying at 50-60¢ has lost money after fees
--- state.json sim summary:
sim keys: ['acc', 'auto_pick', 'autolog', 'events', 'hours', 'joined', 'k_ok', 'last_yes', 'lb_t', 'lt_t', 'mk', 'mk_win', 'mood', 'pending', 'pxh', 'ready', 'run', 'strike', 'sw_dur', 'synth', 'tape', 'ticker', 'unconf', 'ver', 'win']
win start: Sun 20:00 | ticker: KXBTC15M-26DEC132115-15 | ready: True | pending rounds: 0 | marks: {'1': 47188.52, '2': 47201.92, '3': 47219.77}
wallets in state: 115
  v_mult25_raw {'bal': 739.95, 'pos': {'side': 'UP', 'c': 595, 'cost': 260.05000000000007}, 'round trades': 1}
  v_engulf100 {'bal': 1101.0, 'pos': None, 'round trades': 0}
  v_mom3_100 {'bal': 900.18, 'pos': None, 'round trades': 0}
  v_hold_s100_wkend {'bal': 566.1, 'pos': {'side': 'UP', 'c': 217, 'cost': 99.77000000000001}, 'round trades': 2}
  v_hold_s100_nyam {'bal': 1000.0, 'pos': None, 'round trades': 0}
  v_take25 {'bal': 891.09, 'pos': {'side': 'UP', 'c': 54, 'cost': 24.860000000000003}, 'round trades': 2}
  hold {'bal': 35.98, 'pos': {'side': 'DOWN', 'c': 9, 'cost': 5.470000000000001}, 'round trades': 1}
S keys: ['audit', 'cache', 'done', 'history', 'last_win', 'learn_day', 'open', 'path', 'report_t', 'reset_id', 'score_ver', 'sim', 'snap_t', 'tg'] | last error: None
--- agent messages (last 40):
● market-agent.service - BTC 15-minute market agent (paper mode)
     Loaded: loaded (/etc/systemd/system/market-agent.service; enabled; preset: enabled)
     Active: active (running) since Wed 2026-11-18 11:18:03 CST; 3 weeks 4 days ago
 Invocation: 2487d80a7e5c4047a962922ce45396a9
   Main PID: 2095 (python3)
      Tasks: 7 (limit: 9626)
        CPU: 2w 2d 8h 36min 11.759s
     CGroup: /system.slice/market-agent.service
             └─2095 /usr/bin/python3 /home/kylarlovelady/starship/markets/collector.py

Dec 12 19:32:08 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:32:08 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 19:33:07 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:33:07 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 19:48:02 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:48:02 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 20:06:07 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 20:06:07 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 13 19:47:57 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 13 19:47:57 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Notice: journal has been rotated since unit was started, output may be incomplete.
```
