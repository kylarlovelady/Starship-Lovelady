', 'ticker', 'v', 'why']
== sim_windows.jsonl
  keys: ['hold_pnl', 'hour', 'outcome', 'pnl', 'src', 'staked', 'strat', 't', 'trades']
== calls.jsonl
  keys: ['call', 'conf', 'hi', 'kalshi_yes', 'lo', 'locked_at', 'outcome', 'pnl', 'price0', 'price1', 'score', 'signals(exit 0)
```

## 2026-11-16 04:37:01 tasks/queue/121-regime-days-fixed.sh
```
# Kalshi regime days (queue 121, Mon 16 04:37, practice money only)

```
REGIME DAYS (pretend money, fees in). Run Mon 16 04:37
label rule: wild = day range 4%+ or hourly vol 0.5%+; trending = range 2.2%+ and mostly one direction; else calm

day         label       move%  range%  vol/h  s250 pnl   news(n/bad/shock)
2026-10-06  trending    -2.56    3.26   0.40        +0   0/0/0
2026-10-07  calm        -1.76    2.18   0.32        +0   1/0/0
2026-10-08  calm        -0.50    3.23   0.42        +0   2/0/0
2026-10-09  calm        +0.43    1.23   0.26        +0   1/0/0
2026-10-10  calm        +0.40    0.62   0.12        +0   0/0/0
2026-10-11  calm        +1.29    1.37   0.23        +0   0/0/0
2026-10-12  calm        -0.94    3.62   0.37        +0   0/0/0
2026-10-13  calm        +0.42    1.39   0.35        +0   2/0/0
2026-10-14  wild        -2.47    4.05   0.55        +0   1/0/0
2026-10-15  calm        +0.63    3.31   0.46        +0   1/0/0
2026-10-16  calm        -1.06    2.45   0.37        +0   1/1/1
2026-10-17  calm        +0.25    1.22   0.20        +0   0/0/0
2026-10-18  calm        +1.24    2.53   0.29        +0   0/0/0
2026-10-19  calm        -0.57    2.26   0.34        +0   0/0/0
2026-10-20  calm        +0.90    2.35   0.38        +0   1/0/0
2026-10-21  calm        +0.01    2.73   0.39        +0   1/0/0
2026-10-22  trending    -1.60    2.36   0.33        +0   0/0/0
2026-10-23  calm        -0.96    1.71   0.33        +0   1/0/0
2026-10-24  calm        +0.10    2.17   0.29        +0   0/0/0
2026-10-25  calm        -1.01    1.81   0.34        +0   0/0/0
2026-10-26  calm        -0.51    1.43   0.35        +0   0/0/0
2026-10-27  calm        +1.44    2.15   0.31        +0   1/0/0
2026-10-28  calm        -0.82    2.45   0.35        +0   1/1/0
2026-10-29  wild        -2.67    6.70   0.60        +0   2/0/1
2026-10-30  trending    -1.57    2.97   0.43        +0   1/0/0
2026-10-31  calm        +0.77    0.84   0.16        +0   0/0/0
2026-11-01  calm        +0.69    1.32   0.23        +0   0/0/0
2026-11-02  trending    -2.13    2.28   0.38        +0   0/0/0
2026-11-03  trending    +1.52    2.92   0.43        +0   1/0/0
2026-11-04  wild        +3.26    4.12   0.51        +0   0/0/0
2026-11-05  wild        -5.90    6.69   0.61        +0   2/1/0
2026-11-06  calm        +0.53    1.42   0.39        +0   0/0/0
2026-11-07  calm        -0.31    0.78   0.12      +885   0/0/0
2026-11-08  trending    -1.74    2.74   0.47      +351   0/0/0
2026-11-09  calm        +0.39    2.32   0.44      -295   1/0/0
2026-11-10  calm        -1.12    2.84   0.47     -3097   6/1/0
2026-11-11  calm        -0.39    1.73   0.42      +597   8/0/0
2026-11-12  wild        -7.38    7.54   0.55     -1809   39/5/2
2026-11-13  wild        -1.50    5.01   0.62      -245   93/21/10
2026-11-14  wild        -3.99    7.95   0.82     -1375   50/10/4
2026-11-15  wild        +0.23    3.19   0.66      -956   308/111/69

STRATEGY BY KIND OF DAY: total profit (rounds) | profit per round
 CALM (27 days)
   v_hold_s250                -1911 ( 291) |  -6.57 per round
   v_hold_s250_cheap100       -1582 ( 198) |  -7.99 per round
   v_hold_s250_agree          -2251 ( 176) | -12.79 per round
   v_hold_s100                 -963 ( 291) |  -3.31 per round
   hold                        -126 ( 436) |  -0.29 per round
   v_edge10_s100              +1917 (  70) | +27.38 per round
   v_hold_s500                -4502 ( 291) | -15.47 per round
 TRENDING (6 days)
   v_hold_s250                 +351 (  95) |  +3.69 per round
   v_hold_s100                  +17 (  95) |  +0.17 per round
   hold                        -228 ( 188) |  -1.21 per round
   v_hold_s500                +1219 (  95) | +12.83 per round
 WILD (8 days)
   v_hold_s250                -4385 ( 346) | -12.67 per round
   v_hold_s250_cheap100       -1810 ( 346) |  -5.23 per round
   v_hold_s250_agree          -2514 ( 304) |  -8.27 per round
   v_hold_s100                -1307 ( 346) |  -3.78 per round
   hold                         -47 ( 533) |  -0.09 per round
   v_edge10_s100              -1080 ( 123) |  -8.78 per round
   v_hold_s500                -5885 ( 346) | -17.01 per round

(few days per kind means this is a first look only; judge by unseen days.)

---- data file field names (keys only) ----
== calls.jsonl
  keys: ['call', 'conf', 'hi', 'kalshi_yes', 'lo', 'locked_at', 'outcome', 'pnl', 'price0', 'price1', 'score', 'signals', 'src', 'start', 'strike', 'ticker']
   signals -> ['bigtrades', 'book', 'fng', 'funding', 'levels', 'momentum', 'news', 'trend_1h', 'trend_24h', 'trend_4h', 'trend_7d', 'trend_h', 'trend_w', 'whales']
```
(exit 0)
```

## 2026-11-16 04:43:02 tasks/queue/122-check-wild-variant.sh
REFUSED: header must be '#!/bin/bash' then '# QUEUE-OK'

## 2026-11-22 21:10:02 tasks/queue/123-kdp-soft-pink.sh
```
KDP black-gold + pink build started in the background (log ~/kdp-build-g.log)
(exit 0)
```

## 2026-11-22 21:25:02 tasks/queue/124-kdp-softer-pink.sh
```
KDP black-gold + pink build started in the background (log ~/kdp-build-g.log)
(exit 0)
```

## 2026-11-22 21:58:01 tasks/queue/125-kdp-bubblegum.sh
```
KDP black-gold + pink build started in the background (log ~/kdp-build-h.log)
(exit 0)
```

## 2026-11-23 12:58:01 tasks/queue/126-kalshi-update-1123.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-update-1123.md (163 lines)
(exit 0)
```

## 2026-11-28 07:07:02 tasks/queue/127-check-mult25.sh
```
# v_mult25 check (queue 127, Sat 28 07:07)
```
agent: active; repo: 8afb9cf Queue 127: check v_mult25
live flags: {"active": true, "id": 1794764597, "strategy": "auto", "start": 1000.0}
v_mult25 rows: 0
```
(exit 0)
```

## 2026-11-28 07:10:02 tasks/queue/128-kalshi-leaderboard.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-leaderboard.md (165 lines)
(exit 0)
```

## 2026-11-28 07:16:01 tasks/queue/129-kalshi-after-cleanup.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-cleanup-check.md
(exit 0)
```

## 2026-11-28 16:10:02 tasks/queue/130-mult25-wallet.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-mult25-wallet.md
(exit 0)
```

## 2026-11-28 16:19:01 tasks/queue/131-mult-family.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-mult-family.md
(exit 0)
```

## 2026-11-29 07:16:01 tasks/queue/132-mult-family.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-mult-family2.md
(exit 0)
```

## 2026-12-12 19:16:01 tasks/queue/133-kalshi-update-1212.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-update-1212.md
(exit 0)
```

## 2026-12-12 19:31:01 tasks/queue/134-kalshi-time-of-day.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-time-of-day.md (101 lines)
(exit 0)
```

## 2026-12-12 19:43:02 tasks/queue/135-tape-probe.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/tape-probe.md
(exit 0)
```

## 2026-12-12 19:49:01 tasks/queue/136-tape-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-tape-study.md (5 lines)
(exit 0)
```

## 2026-12-12 19:58:01 tasks/queue/137-tape-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-tape-study2.md (59 lines)
(exit 0)
```

## 2026-12-12 20:04:02 tasks/queue/138-tape-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-tape-study3.md (57 lines)
(exit 0)
```

## 2026-12-13 19:37:02 tasks/queue/139-kalshi-update-1213.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-update-1213.md
(exit 0)
```

## 2026-12-13 19:40:02 tasks/queue/140-candle-diagnose.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-diagnose.md
(exit 0)
```

## 2026-12-13 19:49:02 tasks/queue/141-verify-everything.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-verify.md
(exit 0)
```

## 2026-12-13 19:52:02 tasks/queue/142-agent-errors.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-errors.md
(exit 0)
```

## 2026-12-13 19:55:02 tasks/queue/143-rounds-flag.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-rounds-flag.md
(exit 0)
```

## 2026-12-13 19:58:02 tasks/queue/144-kalshi-sync.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-sync.md
(exit 0)
```

## 2026-12-13 20:01:01 tasks/queue/145-new-wallets-trading.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-wallets-now.md
(exit 0)
```

## 2026-12-13 20:04:01 tasks/queue/146-sim-alive.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-sim-alive.md
(exit 0)
```

## 2026-12-13 22:34:01 tasks/queue/147-commodity-probe.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/commodity-probe.md
(exit 0)
```

## 2026-12-13 22:37:02 tasks/queue/148-commodity-probe.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/commodity-probe2.md
(exit 0)
```

## 2026-12-13 22:43:02 tasks/queue/149-multi-fetch.sh
```
ok 
(exit 0)
```

## 2026-12-13 22:46:52 tasks/queue/150-multi-fetch.sh
```
ok 
(exit 0)
```

## 2026-12-13 22:50:42 tasks/queue/151-multi-fetch.sh
```
ok 
(exit 0)
```

## 2026-12-13 22:54:32 tasks/queue/152-multi-fetch.sh
```
ok 
(exit 0)
```

## 2026-12-13 22:58:23 tasks/queue/153-multi-report.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/multi-backtest.md
(exit 0)
```

## 2026-12-13 23:31:02 tasks/queue/154-multi-fetch.sh
```
ok 154
(exit 0)
```

## 2026-12-13 23:34:52 tasks/queue/155-multi-fetch.sh
```
(exit 0)
```

## 2026-12-13 23:38:42 tasks/queue/156-multi-fetch.sh
```
ok 156
(exit 0)
```

## 2026-12-13 23:42:32 tasks/queue/157-multi-fetch.sh
```
ok 157
(exit 0)
```

## 2026-12-13 23:46:23 tasks/queue/158-multi-fetch.sh
```
ok 158
(exit 0)
```

## 2026-12-13 23:50:13 tasks/queue/159-multi-fetch.sh
```
ok 159
(exit 0)
```

## 2026-12-13 23:51:05 tasks/queue/160-multi-report.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/multi-backtest.md
(exit 0)
```

## 2026-12-14 01:22:02 tasks/queue/161-multi-report.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/multi-backtest-volume.md
(exit 0)
```

## 2026-12-15 08:52:02 tasks/queue/162-home-inventory.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/home-inventory.md
(exit 0)
```

## 2026-12-15 09:07:02 tasks/queue/163-unmute-mic.sh
```
done
(exit 0)
```

## 2026-12-15 09:13:02 tasks/queue/164-why-no-reply.sh
```
done
(exit 0)
```

## 2026-12-15 09:16:02 tasks/queue/165-mic-service.sh
```
done
(exit 0)
```

## 2026-12-15 09:19:01 tasks/queue/166-mic-by-name.sh
```
7:--mic-command '/home/kylarlovelady/hub-mic.py plughw:CARD=AC44,DEV=0' \
Recording WAVE '/tmp/mictest.wav' : Signed 16 bit Little Endian, Rate 16000 Hz, Mono
done
(exit 0)
```

## 2026-12-15 10:04:02 tasks/queue/167-stuck-listening.sh
```
done
(exit 0)
```

## 2026-12-15 10:07:02 tasks/queue/168-tts-error.sh
```
done
(exit 0)
```

## 2026-12-15 10:10:03 tasks/queue/169-elevenlabs-state.sh
```
done
(exit 0)
```

## 2026-12-15 10:13:02 tasks/queue/170-restart-ha.sh
```
done
(exit 0)
```

## 2026-12-15 10:31:02 tasks/queue/171-false-trigger.sh
```
done
(exit 0)
```

## 2026-12-15 10:34:01 tasks/queue/172-tune-and-health.sh
```
old threshold: 0.8 new: 0.9
container up with threshold 0.9
active
# Home voice health (auto, every 5 minutes)

Updated Tue 15 10:34. **ALL OK**

- OK   microphone card present: AC-44 USB mic found
- OK   speaker card present: Pebble speaker found
- OK   speaker setting matches card: run-hub.sh plays to card 2, the Pebble is card 2
- OK   mic setting uses the card name: run-hub.sh mic command: by name
- OK   satellite service running: active
- OK   mic stream connected: 0 'Mic service disconnected' lines in 6 min
- OK   no speech errors: none in 6 min
- OK   wake word service answering: port 10400
- OK   speech to text service answering: port 10300
- OK   piper voice service answering: port 10200
- OK   satellite service answering: port 10700
- OK   no wake-ups (TV on, nobody talking): quiet
(exit 0)
```

## 2026-12-15 10:37:02 tasks/queue/173-wake-log-lines.sh
```
done
(exit 0)
```

## 2026-12-15 10:40:03 tasks/queue/174-wake-models.sh
```
done
(exit 0)
```

## 2026-12-15 10:43:02 tasks/queue/175-only-hey-jarvis.sh
```
wake container up: hey_jarvis, trigger-level 3, threshold 0.9
active
docker_run.sh --uri tcp://0.0.0.0:10400 --preload-model hey_jarvis --trigger-level 3 --threshold 0.9
(exit 0)
```

## 2026-12-15 10:49:02 tasks/queue/176-latency.sh
```
done
(exit 0)
```

## 2026-12-15 10:55:03 tasks/queue/177-alarmd-install.sh
```
done
(exit 0)
```

## 2026-12-15 10:58:02 tasks/queue/178-agent-install.sh
```
done
(exit 0)
```

## 2026-12-15 11:31:01 tasks/queue/179-time-the-reply.sh
REFUSED: contains a command on the deny list

## 2026-12-15 14:16:02 tasks/queue/180-kalshi-update-1215.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/kalshi-update-1215.md
(exit 0)
```

## 2026-12-15 14:16:35 tasks/queue/181-time-the-reply.sh
```
done
(exit 0)
```

## 2026-12-15 14:19:02 tasks/queue/182-data-shapes.sh
```
done
(exit 0)
```

## 2026-12-15 14:22:01 tasks/queue/183-oracle-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-study-183.md
(exit 0)
```

## 2026-12-15 14:24:42 tasks/queue/184-oracle-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-study-184.md
(exit 0)
```

## 2026-12-15 14:24:54 tasks/queue/185-oracle-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-study-185.md
(exit 0)
```

## 2026-12-15 14:25:07 tasks/queue/186-oracle-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-study-186.md
(exit 0)
```

## 2026-12-15 14:25:20 tasks/queue/187-oracle-study.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-study-187.md
(exit 0)
```

## 2026-12-15 14:28:02 tasks/queue/1810-oracle-delay40.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-delay40.md
(exit 0)
```

## 2026-12-15 14:28:24 tasks/queue/188-oracle-delay10.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-delay10.md
(exit 0)
```

## 2026-12-15 14:28:45 tasks/queue/189-oracle-delay20.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-delay20.md
(exit 0)
```

## 2026-12-15 14:29:07 tasks/queue/191-quote-staleness.sh
```
done
(exit 0)
```

## 2026-12-15 14:31:02 tasks/queue/191-quote-staleness.sh
```
done
(exit 0)
```

## 2026-12-15 14:34:02 tasks/queue/193-quote-sources.sh
```
done
(exit 0)
```

## 2026-12-15 14:37:02 tasks/queue/194-oracle-fresh0.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-fresh0.md
(exit 0)
```

## 2026-12-15 14:39:37 tasks/queue/195-oracle-fresh10.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-fresh10.md
(exit 0)
```

## 2026-12-15 14:39:54 tasks/queue/196-oracle-fresh20.sh
```
wrote /home/kylarlovelady/starship/memory/inbox/oracle-fresh20.md
(exit 0)
```

## 2026-12-18 16:22:02 tasks/queue/197-wake-mic-gain.sh
```
done
(exit 0)
```

## 2026-12-18 16:25:02 tasks/queue/198-mic-boost.sh
```
7:--mic-command '/home/kylarlovelady/hub-mic.py plughw:CARD=AC44,DEV=0' \
8:--mic-volume-multiplier 2.5 \
done
(exit 0)
```

## 2026-12-18 21:43:02 tasks/queue/199-cockpit-install.sh
```
-rw-rw-r-- 1 kylarlovelady kylarlovelady 27012 Dec 18 21:43 /home/kylarlovelady/
1
collector service: active
mybets endpoint:
{"on": true}
(exit 0)
```

## 2026-12-19 00:46:02 tasks/queue/200-cockpit-check.sh
```
try 1: 
try 2: 
try 3: 
collector.py v-line: # v11.1 restart: Cockpit page practice buttons (/bet, /mybets); v11.0 restart: found the o
collector uptime: Wed 2026-11-18 11:18:03 CST
page: 000
(exit 0)
```

## 2026-12-19 00:49:02 tasks/queue/201-cockpit-check2.sh
```
try 1: {"bal": 1000.0, "wins": 0, "losses": 0, "log": [], "pos": null, "live": false, "q": {"up": 0.8, "down": 0.20999999999999996}, "armed": false}
page: 200
repo marker on Pi: # v11.1 restart: Cockpit page practice buttons (/bet, /mybet
service since: Wed 2026-11-18 11:18:03 CST
Dec 18 21:45:28 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 18 21:45:28 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 18 22:00:17 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 18 22:00:17 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
(exit 0)
```

## 2026-12-19 01:07:02 tasks/queue/202-cockpit-install2.sh
```
try 1: {"on": true}
try 2: {"on": true}
try 3: {"ticker": "KXBTC15M-26DEC190215-15", "strike": 47024.75, "close_ep": 1797664500, "now": 1797664062.1791005, "yes_bid": 68.0, "yes_ask": 69.0, "bid_size": 3054.2, "ask_size": 12171.87, "state": "open", "new_round": false, "age_boo
quote ms: 0.001397
quote ms: 0.001556
quote ms: 0.001306
(exit 0)
```

## 2026-12-19 01:13:02 tasks/queue/203-kalshi-raw.sh
```
{"can_close_early": true, "close_time": "2026-12-19T07:15:00Z", "created_time": "2026-12-18T21:00:47.99446Z", "custom_strike": {"round_digits": "2"}, "event_ticker": "KXBTC15M-26DEC190215", "exchange_index": 2, "expected_expiration_time": "2026-12-19T07:20:00Z", "expiration_value": "", "floor_strike": 47024.75, "last_price_dollars": "0.7200", "latest_expiration_time": "2026-12-26T07:15:00Z", "market_type": "binary", "no_ask_dollars": "0.2800", "no_bid_dollars": "0.2700", "no_sub_title": "Target price: TBD", "notional_value_dollars": "1.0000", "occurrence_datetime": "2026-12-19T07:20:00Z", "open_interest_fp": "607781.43", "open_time": "2026-12-19T07:00:00Z", "previous_price_dollars": "0.0000", "previous_yes_ask_dollars": "0.0000", "previous_yes_bid_dollars": "0.0000", "price_level_structure": "tapered_deci_cent", "price_ranges": [{"end": "0.1000", "start": "0.0000", "step": "0.0010"}, {"end": "0.9000", "start": "0.1000", "step": "0.0100"}, {"end": "1.0000", "start": "0.9000", "step": "0.0010"}], "result": "", "rules_primary": "If the simple average of the sixty seconds of CF Benchmarks' BRTI before 2:15 AM EST on Dec 19, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 2:00 AM EST on December 19, 2026, then the market resolves to Yes.", "rules_secondary": "Not all cryptocurrency price data is the same. While checking a source like Google or Coinbase may help guide your decision, the price used to determine this market is based on CF Benchmarks' corresponding Real Time Index (RTI). At the last minute before expiration, 60 RTI prices are collected. The official and final value is the average of these prices, rounded to the nearest 2 decimal places.", "settlement_bounds_type": "default", "settlement_timer_seconds": 1, "status": "active"

=== ORDERBOOK KXBTC15M-26DEC190215-15
{"orderbook_fp":{"no_dollars":[["0.1100","5394.00"],["0.1200","1908.03"],["0.1300","2686.00"],["0.1400","1903.43"],["0.1500","242.12"]],"yes_dollars":[["0.8000","4405.01"],["0.8100","2422.00"],["0.8200","1676.46"],["0.8300","2792.88"],["0.8400","3028.81"]]}}

=== TRADES
{"cursor":"EhIKEAcoubPs8ZrLY2vYQSxDs3saDAj-3JjZBhDg_LCvAQ","trades":[{"count_fp":"59.02","created_time":"2026-12-19T07:13:02.510153Z","is_block_trade":false,"no_price_dollars":"0.1600","taker_book_side":"ask","taker_outcome_side":"no","taker_side":"no","ticker":"KXBTC15M-26DEC190215-15","trade_id":"0728b9b3-ecf1-a19f-e422-2e85599b062f","yes_price_dollars":"0.8400"},{"count_fp":"29.51","created_time":"2026-12-19T07:13:02.415682Z","is_block_trade":false,"no_price_dollars":"0.1600","taker_book_side":"ask","taker_outcome_side":"no","taker_side":"no","ticker":"KXBTC15M-26DEC190215-15","trade_id":"0728b9b3-ecf1-a35b-9cab-2cc54e932943","yes_price_dollars":"0.8400"},{"count_fp":"3.29","created_time":"2026-12-19T07:13:02.41229Z","is_block_trade":false,"no_price_dollars":"0.1500","taker_book_side":"bid","taker_outcome_side":"yes","taker_side":"yes","ticker":"KXBTC15M-26DEC190215-15","trade_id":"07

=== SERIES
{"series":{"additional_prohibitions":["Persons who are employed by any of the Source Agencies are not permitted to trade on the Contract.","Persons who hold any material, non-public information on the Underlying are not permitted to trade on the Contract."],"categories":["Crypto"],"category":"Crypto","contract_terms_url":"https://assets.kalshi.com/contract_terms/CRYPTO.pdf","contract_url":"https://assets.kalshi.com/regulatory/product-certifications/CRYPTO.pdf","exchange_index":2,"fee_multiplier":1,"fee_type":"quadratic","frequency":"fifteen_min","last_updated_ts":"2026-12-14T23:58:25.097878Z","product_metadata":{"important_info":{"id":"CRYPTO15M-bulk-2026-04-20","markdown":"**Important infor

=== LAST SETTLED
{"cursor":"CgwI_72W2QYQqPf3vAISF0tYQlRDMTVNLTI2REVDMTkwMjAwLTAw","markets":[{"can_close_early":true,"close_time":"2026-12-19T07:00:00Z","created_time":"2026-12-18T21:00:47.664665Z","custom_strike":{"round_digits":"2"},"event_ticker":"KXBTC15M-26DEC190200","exchange_index":2,"expected_expiration_time":"2026-12-19T07:05:00Z","expiration_value":"47024.75","floor_strike":47035.2,"last_price_dollars":"0.0010","latest_expiration_time":"2026-12-26T07:00:00Z","market_type":"binary","no_ask_dollars":"1.0000","no_bid_dollars":"0.0000","no_sub_title":"Target price: TBD","notional_value_dollars":"1.0000","occurrence_datetime":"2026-12-19T07:05:00Z","open_interest_fp":"1411884.24","open_time":"2026-12-19T06:45:00Z","previous_price_dollars":"0.0000","previous_yes_ask_dollars":"0.0000","previous_yes_bid_dollars":"0.0000","price_level_structure":"tapered_deci_cent","price_ranges":[{"end":"0.1000","start":"0.0000","step":"0.0010"},{"end":"0.9000","start":"0.1000","step":"0.0100"},{"end":"1.0000","start":"0.9000","step":"0.0010"}],"result":"no","rules_primary":"If the simple average of the sixty seconds of CF Benchmarks' BRTI before 2:00 AM EST on Dec 19, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 1:45 AM EST on December 19, 2026, then the market resolves to Yes.","rules_secondary":"Not all cryptocurrency price data is the same. While checking a source like Google or Coinbase may help guide your decision, the price used to determine this market is ba
(exit 0)
```

## 2026-12-19 01:19:02 tasks/queue/204-cockpit-verify.sh
```
--- sample 1
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 56.00000000000001, 'yes_ask': 57.0, 'volume': None, 'oi': None, 'last': None, 'state': 'open', 'age_book': 0.0}
checks: None
prev: None
trades: []
kalshi raw book: best yes bid 56.99999999999999 best no bid 42.0 => yes ask 58.0
kalshi market: strike 47070.38 volume 1539558.99 oi 599781.16 last 0.5900 close 2026-12-19T07:30:00Z
--- sample 2
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 57.99999999999999, 'yes_ask': 59.0, 'volume': None, 'oi': None, 'last': None, 'state': 'open', 'age_book': 0.0}
checks: None
prev: None
trades: []
kalshi raw book: best yes bid 59.0 best no bid 40.0 => yes ask 60.0
kalshi market: strike 47070.38 volume 1581205.43 oi 618671.91 last 0.5700 close 2026-12-19T07:30:00Z
--- sample 3
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 61.0, 'yes_ask': 62.0, 'volume': None, 'oi': None, 'last': None, 'state': 'open', 'age_book': 0.0}
checks: None
prev: None
trades: []
kalshi raw book: best yes bid 61.0 best no bid 38.0 => yes ask 62.0
kalshi market: strike 47070.38 volume 1581205.43 oi 618671.91 last 0.5700 close 2026-12-19T07:30:00Z
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,json;print(len(json.load(sys.stdin)['h']))
                              ~~~~~~~~~~~~~~~~~~~~^^^^^
KeyError: 'h'
HTTP /hist points: 
(exit 0)
```

## 2026-12-19 01:25:03 tasks/queue/205-cockpit-verify2.sh
```
--- sample 1
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 86.0, 'yes_ask': 87.0, 'volume': 3482837.7, 'oi': 818598.35, 'last': 0.64, 'state': 'open', 'age_book': 0.0}
checks: [['Bid is below ask', True, '86.0 / 87.0'], ["Book matches Kalshi's market list", False, 'differs by 22.0 cents (list can lag)'], ['Down price = 100 minus Up price', False, 'Down bid 13.0 vs 35.0'], ['Round ends on a quarter hour', True, '07:30 UTC'], ["Target equals last round's final average", True, 'target 47070.38, last final 47070.38'], ['Book is fresh', True, '0.0 s old']]
prev: {'ticker': 'KXBTC15M-26DEC190215-15', 'result': 'yes', 'final': 47070.38, 'strike': 47024.75, 'close_ep': 1797664500}
trades: [{'t': 1797665252.102111, 'n': 0.67, 'yes': 86.0, 'side': 'no'}, {'t': 1797665252.101614, 'n': 12.05, 'yes': 86.0, 'side': 'no'}]
kalshi raw book: best yes bid 91.4 best no bid 8.5 => yes ask 91.5
kalshi market: strike 47070.38 volume 3639506.29 oi 815018.11 last 0.7900 close 2026-12-19T07:30:00Z
--- sample 2
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 95.3, 'yes_ask': 95.4, 'volume': 3751892.29, 'oi': 806761.91, 'last': 0.86, 'state': 'open', 'age_book': 0.0}
checks: [['Bid is below ask', True, '95.3 / 95.4'], ["Book matches Kalshi's market list", False, 'differs by 10.3 cents (list can lag)'], ['Down price = 100 minus Up price', False, 'Down bid 4.6 vs 14.0'], ['Round ends on a quarter hour', True, '07:30 UTC'], ["Target equals last round's final average", True, 'target 47070.38, last final 47070.38'], ['Book is fresh', True, '0.0 s old']]
prev: {'ticker': 'KXBTC15M-26DEC190215-15', 'result': 'yes', 'final': 47070.38, 'strike': 47024.75, 'close_ep': 1797664500}
trades: [{'t': 1797665256.97255, 'n': 868.15, 'yes': 94.4, 'side': 'no'}, {'t': 1797665256.97255, 'n': 362.35, 'yes': 94.4, 'side': 'no'}]
kalshi raw book: best yes bid 95.6 best no bid 4.3 => yes ask 95.7
kalshi market: strike 47070.38 volume 3751892.29 oi 806761.91 last 0.8600 close 2026-12-19T07:30:00Z
--- sample 3
cockpit: {'ticker': 'KXBTC15M-26DEC190230-30', 'strike': 47070.38, 'close_ep': 1797665400, 'yes_bid': 97.0, 'yes_ask': 97.1, 'volume': 3751892.29, 'oi': 806761.91, 'last': 0.86, 'state': 'open', 'age_book': 0.0}
checks: [['Bid is below ask', True, '97.0 / 97.1'], ["Book matches Kalshi's market list", False, 'differs by 12.0 cents (list can lag)'], ['Down price = 100 minus Up price', False, 'Down bid 2.9 vs 14.0'], ['Round ends on a quarter hour', True, '07:30 UTC'], ["Target equals last round's final average", True, 'target 47070.38, last final 47070.38'], ['Book is fresh', True, '0.0 s old']]
prev: {'ticker': 'KXBTC15M-26DEC190215-15', 'result': 'yes', 'final': 47070.38, 'strike': 47024.75, 'close_ep': 1797664500}
trades: [{'t': 1797665261.885787, 'n': 1.39, 'yes': 97.1, 'side': 'yes'}, {'t': 1797665261.885787, 'n': 3.23, 'yes': 97.1, 'side': 'yes'}]
kalshi raw book: best yes bid 96.6 best no bid 3.3000000000000003 => yes ask 96.7
kalshi market: strike 47070.38 volume 3751892.29 oi 806761.91 last 0.8600 close 2026-12-19T07:30:00Z
HTTP /hist points: 321
(exit 0)
```

## 2026-12-19 02:10:02 tasks/queue/206-ladder-backtest.sh
```
rounds replayed: 0
lad_fix2         rounds traded    0 wins    0 profit      0.00 invested      0.00 ROI None%
lad_trail20      rounds traded    0 wins    0 profit      0.00 invested      0.00 ROI None%
lad_trail20_be   rounds traded    0 wins    0 profit      0.00 invested      0.00 ROI None%
lad_trail35_be   rounds traded    0 wins    0 profit      0.00 invested      0.00 ROI None%
lad_hold         rounds traded    0 wins    0 profit      0.00 invested      0.00 ROI None%
(exit 0)
```

## 2026-12-19 02:10:03 tasks/queue/207-ladder-live.sh
```
lad_fix2 {'bal': 1000.0, 'rounds': 0, 'wins': 0, 'profit': 0.0, 'invested': 0.0, 'roi': None, 'open': False, 'last': None}
lad_trail20 {'bal': 1000.0, 'rounds': 0, 'wins': 0, 'profit': 0.0, 'invested': 0.0, 'roi': None, 'open': False, 'last': None}
lad_trail20_be {'bal': 1000.0, 'rounds': 0, 'wins': 0, 'profit': 0.0, 'invested': 0.0, 'roi': None, 'open': False, 'last': None}
lad_trail35_be {'bal': 1000.0, 'rounds': 0, 'wins': 0, 'profit': 0.0, 'invested': 0.0, 'roi': None, 'open': False, 'last': None}
lad_hold {'bal': 1000.0, 'rounds': 0, 'wins': 0, 'profit': 0.0, 'invested': 0.0, 'roi': None, 'open': False, 'last': None}
Dec 19 01:22:25 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 19 01:37:21 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 19 01:37:21 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 19 02:09:20 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 19 02:09:20 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
(exit 0)
```

## 2026-12-19 02:16:02 tasks/queue/208-ladder-debug.sh
```
ticks-20261102.jsonl.gz
ticks-20261103.jsonl.gz
ticks-20261104.jsonl.gz
48
-rw-rw-r-- 1 kylarlovelady kylarlovelady 802169 Dec 18 04:10 history/rounds.jsonl
files 1
ticks-20261219.jsonl rows 6874 with yes_bid_dollars 6805 tickers 11
keys ['close_time', 'floor_strike', 'last_price_dollars', 'ticker', 'volume_fp', 'yes_ask_dollars', 'yes_ask_size_fp', 'yes_bid_dollars', 'yes_bid_size_fp']
{"t": 1797660001.2, "px": 47011.67, "k": {"ticker": "KXBTC15M-26DEC190100-00", "close_time": "2026-12-19T06:00:00Z", "floor_strike": 46922.69, "yes_bid_dollars": "0.9990", "yes_ask_dollars": "1.0000", "yes_bid_size_fp": "776817.17", "yes_ask_size_fp": "0.00", "last_price_dollars": "0.9990", "volume_fp": "6871423.64"}, "left": -1, "ob": {"yes_dollars": [["0.9950", "1146.68"], ["0.9960", "1601.76"], ["0.9970", "43.85"], ["0.9980", "9051.02"], ["0.9990", "686281.73"]]}, "ks": {"cur": {"status": "ac
[{'ticker': 'KXBTC15M-26DEC170545-45', 'open': 1797503400, 'close': 1797504300, 'strike': 45229.7, 'result': 'UP'}, {'ticker': 'KXBTC15M-26DEC170530-30', 'open': 1797502500, 'close': 1797503400, 'strike': 45117.28, 'result': 'UP'}, {'ticker': 'KXBTC15M-26DEC170515-15', 'open': 1797501600, 'close': 1797502500, 'strike': 44913.04, 'result': 'UP'}]
(exit 0)
```

## 2026-12-19 02:19:02 tasks/queue/209-ladder-backtest2.sh
```
(exit 0)
```

## 2026-12-19 02:28:01 tasks/queue/209-ladder-backtest2.sh
```
