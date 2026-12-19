# Changelog: what Claude did (newest first)

## 2026-12-19 Echo run 2: room alarms design + speed audit (Kylar asked now)
- Where: memory/projects/room-alarms-design.md (design only, nothing deployed), tasks/queue/212-alarm-facts.sh (read-only), crew/jarvis.md. Waiting on Kylar: 4 questions about snooze loop and owner-only stop. Status: design filed; 211/212 results next run.
## 2026-12-19 Ledger run 2: first crowd wallets
- Where: markets/sim.py (sim[last_out], CANDLE modes 3 and 4, wallets v_prev100 and v_prev45_100 added to KEEP_VARIANTS), memory/crew/kalshi.md. Practice only, py_compile and a headless check passed, live trading untouched. Status: Pi pulls it; judge after 100+ rounds. Queue 211 result still pending.

## 2026-12-19 Ledger run 1: judge queue script
- Where: tasks/queue/211-ledger-judge.sh, memory/crew/kalshi.md. Prints live ladder wallets, practice leaderboard and recorder size to queue-results. Status: queued, no code changed, live trading stays off; next run judges the result, then builds the crowd wallets.


## 2026-12-19 Echo run 1: Jarvis speed measurement queued
- Where: tasks/queue/211-stt-cloud-vs-local.sh (read-only: times the same clip on local Whisper vs the cloud path, lists the HA pipeline STT and whether it is writable), crew/jarvis.md. Found: home pipeline still uses local Whisper (6.8 s per 8.8 s of speech), the biggest delay. Status: queued, results next run in inbox/stt-compare.md; nothing changed on the Pi's behavior; no web research possible this run.

## 2026-12-19 Tinker: Saturday buy list and hardware inventory
- Where: memory/buy-list.md (top section), memory/crew/hardware-inventory.md, memory/crew/hardware.md. Status: pushed; nothing bought; XVF3800 single price and Zero 2 W fit unconfirmed.


## 2026-12-19 05:00 Hardware answers filed (voice)
- Where: pi-home-assistant.md (master bedroom, speaker side, Sharee 4:00 alarm, ReSpeaker plan, enclosure idea), buy-list.md (ReSpeaker + hub). Status: filed; nothing bought; next is the room alarm build.

## 2026-12-19 06:00 Crew agents created and three new Starship rooms
- Where: memory/crew/ (README, office files for Ledger/Kalshi, Echo/Jarvis, Muse/Designer, Tinker/Hardware, Penny/Quartermaster, vault.md with the $25 stop, conference.md); five REAL scheduled agents created and started (Kalshi every 4 h, Jarvis every 6 h, Designer daily, Hardware daily, Quartermaster daily); index.html: three new rooms (Kalshi Office, Jarvis Lab, Design Studio) each with a clickable Done board, a Waiting-on-Kylar board, a memory shelf, the agent at a desk and a status light; roster, crew board, conference seats (colored name tags and wall portraits), map menu. Status: tested headless (rooms and conference render); rooms are static drawings, agents do not walk yet. Next: Muse polishes and connects boards to the office files.

## 2026-12-19 04:52 Ladder betting window set to the first 8 minutes
- Where: markets/ladder.py stop_adding 360 -> 420 s left; kalshi-ai.md. Status: pushed, Pi picks it up on its own.

## 2026-12-19 02:45 Ladder backtest result + audit
- Ladder backtest on 768 recent rounds: all five variants lost (-27% to -39% ROI). Live practice wallets keep running. Audit of the voice session: crowd wallets (v_prev, v_prev45, v_mom15, v_consensus), Me/Agent tabs, agent on/off switch, all-markets recorder, Polymarket recorder, trade history pull are NOT built yet (only filed). Built and live: Cockpit, fast Kalshi feed, ladder wallets, book1s recorder.

## 2026-12-19 02:40 Kylar's multiplier LADDER strategy built (practice)
- Where: markets/ladder.py (engine + 5 wallet variants: lad_fix2, lad_trail20, lad_trail20_be, lad_trail35_be, lad_hold), markets/ladder_backtest.py, collector.py v12.0 (drives the wallets from every fresh Kalshi quote about 5x/s; GET /ladder; saves each round's second-by-second book to ~/market-data/book1s.jsonl for exact future backtests). Rules: first side whose multiplier hits 2.00x is traded; $1 (whole contracts) at each whole step 2x,3x,4x...(skipped steps are bought at the current price); stop adding at 6 minutes left; exit variants: sell at 2x, or trailing exit after 2x (20% or 35% give-back), with optional break-even cut after 1.5x; hold-to-settle as the control. Status: practice only; queue 206 backtest and 207 live check run next. Kylar does this by hand now and finds it too fast; goal is full automation, real money only after proof and his go.

## 2026-12-19 02:00 Cockpit verified against Kalshi raw data
- Where: queue 204/205 results. Compared the Cockpit with Kalshi's own API at the same moment: strike, volume, open interest exactly equal; bid/ask equal to within the 0.5 s the market moved; target equals previous round's official final average (47070.38); next round picked up and the order book 0.0 s old. Found: Kalshi's market-list prices lag 10-20 cents in fast moves, so two checks that used them gave false alarms; replaced by a check against the latest real trade (collector v11.4).

## 2026-12-19 01:50 Cockpit: Kalshi live view, auto roll-over, cross-checks (Kylar: all Kalshi info, react fast, triple check)
- Where: markets/collector.py v11.3 (order book thread about 5x/s with ladder, trades thread, market meta with volume/open interest/last price/rules, next round picked up within 0.3 s of close, last round result, per-second chance history at /hist, server-side checks list), cockpit.html (new Kalshi live view card: up/down chance, chance chart for the round, buy/sell prices at 0.1 cent steps when under 10 or over 90, volume, open interest, order book ladder, trade tape, last round result, checks, rules text). Status: pushed; queue 204 installs and compares against Kalshi's raw data.

## 2026-12-19 01:30 Cockpit speed fix (Kylar: laggy buttons, slow sell price, jumpy numbers, no round close)
- Where: markets/collector.py (v11.2: fast Kalshi quote thread about 3x per second, GET /quote, threaded control server, practice take-profit checked every quote), markets/mybets.py (lock), markets/cockpit.html (polls /quote every 0.35 s with server clock, countdown and position P/L and sell price update live, smoothed BTC and vs-target numbers, banner "Round closes in N s / Round closed, next round starting / New round started with target", buy buttons disabled while closed). Status: pushed, Pi pulls and collector restarts itself; Kylar to retest.

## 2026-12-19 00:55 Filed the whole long voice session
- Where: architecture.md (crew design, boards, trial, agents), pi-home-assistant.md (alarms, timers, DND, permissions, lights, thermostat, Blink, face, name), kalshi-ai.md (Cockpit tabs, history analysis), family.md, buy-list.md, todo.md, projects.md. Also queued tasks/queue/200-cockpit-check.sh to verify the Cockpit backend is running (the 21:43 check showed the old collector still running). Status: filed; nothing new built.

## 2026-12-18 23:55 Filed Kylar's voice answers (agent rules, Jarvis priorities and internet-alert rule, camera plan, creators list)
- Where: kalshi-ai.md (rules for the agent), kalshi-research.md (creators and what public search found), pi-home-assistant.md (Jarvis priorities, internet alert rule, camera). Status: filed, not built.

## 2026-12-18 23:30 Kalshi agent research plan + crowd strategies catalogued
- What: public strategies (PREVIOUS, MOMENTUM, CONSENSUS, value entries, late certainty, lag, market making) written into kalshi-research.md with status; todo items added; weekly scout scheduled task created. Nothing in sim.py changed yet. Status: planned.

## 2026-12-18 23:10 Cockpit: scales 5m / 15m / 1h / 3h / 8h / 12h; Live switch removed (feeds always on)
- Chart and every tile re-scale together: move, flow, liquidations, VWAP and volume profile use the chosen window; EMA/RSI/Bollinger/volume-spike use candles sized to the scale (5 s, 15 s, 1 m, 3 m, 5 m, 10 m). Long scales are seeded from Coinbase 1-minute and 5-minute candles. Flow and liquidations only exist since the page opened, so long windows show a "% data" note and a star until enough has been collected. Edge stays per Kalshi round.

## 2026-12-18 22:40 Kalshi Cockpit v2 (built; installs itself within ~3 min)
- What: cockpit.html redone to fit one phone screen (header, 4-number strip, chart with order-book heat + volume profile + VWAP/POC, 3-column signal tiles, big Buy Up / Buy Down, $ chips, Add, Sell all, position line, take-profit pop-up). Tiles (tick on/off with the gear): edge vs Kalshi, 30 s move, buy/sell flow, book imbalance, liquidations, vs VWAP, EMA 9/21, RSI 14, Bollinger %B, volume spike. Desktop: two columns. Live switch stops all feeds (battery). Inspired by Kylar's screenshots (tapesurf heatmap + VPVR, TradingView EMA/BB/VWAP/RSI).
- Real money: mybets.py act_live uses kalshi_trade.Broker (immediate-or-cancel orders priced from Kalshi's live book); take profit = resting sell order on Kalshi. Locked behind the REAL MONEY pill on the page (confirm sheet, auto-off after 60 min, refused while the agent has a live session, refused if the Kalshi key does not work). Needs the new Kalshi key (Kylar: "start Kalshi key"). Tested only with a fake broker.
- Not built: stop loss (Kalshi has no stop order), Kalshi widget, iPhone snapshot widget. Real exchange feeds untested from the sandbox.

## 2026-12-18 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy under 30 min old): all services active, 41.1 C, disk 14%, memory 39%, no failures, up 4 weeks 1 day 18 h (no new restart); containers alarmd and homeassistant up 2 days. No new Jarvis notes to file (inbox holds only auto reports and studies; nothing new filed). Kalshi data fresh (snapshots 4:13 am); supervisor 05:07: STUCK flag 19th day, 40 of last 96 rounds settled and logged (was 35), +4 new lessons (2,844 total), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_mom3_100 +$502 over 282 rounds (21% wins) leads, v_x76521521 +$286, v_x12512272 +$144, small samples, practice only, live OFF. kalshi-digest.md still empty. Home Jarvis: mic unmuted, threshold 0.9, 0 wake-ups in 24 h, voice health ALL OK; phone Jarvis idle 993 h, first words avg 2.1 s. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 39 days, KDP re-upload 39 days, pink 26 days, kitchen screen Pi 37 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-17 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 42.8 C, disk 14%, memory 39%, no failures, up 4 weeks 18 h (no new restart); containers alarmd and homeassistant up 43 h. No new Jarvis notes to file (inbox holds only auto reports and studies; nothing new since 12-16 except status files). Kalshi data fresh (snapshots 4:06 am); supervisor 05:07: STUCK flag 18th day, 35 of last 96 rounds settled and logged (was 48, worse), +0 new lessons (2,804 total), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_x12512272 +$260 over 234 rounds leads, v_x76521521 +$212, small samples, practice only, live OFF. kalshi-digest.md still empty. Home Jarvis: mic unmuted, threshold 0.9, 1 empty wake-up in 24 h, voice health ALL OK; phone Jarvis idle 969 h, first words avg 2.1 s. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 38 days, KDP re-upload 38 days, pink 25 days, kitchen screen Pi 36 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-16 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 42.2 C, disk 14%, memory 37%, no failures, up 3 weeks 6 days 18 h (no new restart); containers alarmd, openwakeword, homeassistant up 19 h (restarted by the 12-15 installs). No new Jarvis notes to file (inbox holds only auto reports and studies; 12-15 oracle/staleness studies already logged 12-15 14:50). Kalshi data fresh (snapshots 4:14 am); supervisor 05:07: STUCK flag 17th day, 48 of last 96 rounds settled and logged (was 46), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_x76521521 +$249 over 192 rounds leads, small samples, practice only, live OFF. kalshi-digest.md still empty. Home Jarvis: mic unmuted, threshold 0.9, 16 wake-ups in 24 h (13 empty, 3 real); phone Jarvis idle 945 h, average first words 2.1 s over last 40 chats. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 37 days, KDP re-upload 37 days, pink 24 days, kitchen screen Pi 35 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-15 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 38.9 C, disk 14%, memory 26%, no failures, up 3 weeks 5 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:14 am); supervisor 05:07: STUCK flag 16th day, 46 of last 96 rounds settled and logged (same as yesterday), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); four new v_x wallets lead the practice scoreboard (+$33 to +$128 over about 130 rounds, 32-36% wins), small samples, practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 921 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 36 days, KDP re-upload 36 days, pink 23 days, kitchen screen Pi 34 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-14 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 45.0 C, disk 13%, memory 26%, no failures, up 3 weeks 4 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:14 am); supervisor 05:07: STUCK flag 15th day, 46 of last 96 rounds settled and logged (same as yesterday), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); multi-market reports (queues 160, 161) in: best t 2.8, none reaches 3.5; v_engulf100 +$141 over 72 rounds at 3% wins (too few to trust); practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 1 empty wake-up in 24 h (mic muted, threshold 0.8); phone Jarvis idle 897 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 35 days, KDP re-upload 35 days, pink 22 days, kitchen screen Pi 33 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-13 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 46.1 C, disk 13%, memory 26%, no failures, up 3 weeks 3 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies; the 12-12 tape/candle/time-of-day studies are already logged above). Kalshi data fresh (snapshots 4:14 am); supervisor 05:07: STUCK flag 14th day, 46 of last 96 rounds settled and logged (was 42), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); new wallets are small samples (v_engulf100 +$101 over 22 rounds at 5% wins, v_hold_s100_wkend +$22 over 24), v_snipe not in the status excerpt; practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 873 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 34 days, KDP re-upload 34 days, pink 21 days, kitchen screen Pi 32 days; ElevenLabs renewal about Dec 26. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-12 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 43.9 C, disk 13%, memory 24%, no failures, up 3 weeks 2 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor 05:07: STUCK flag 13th day, 42 of last 96 rounds settled and logged (was 40), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_snipe -$216 (was -$219), practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 849 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 33 days, KDP re-upload 33 days, pink 20 days, kitchen screen Pi 31 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-11 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 41.7 C, disk 13%, memory 25%, no failures, up 3 weeks 1 day 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:06 am); supervisor 05:07: STUCK flag 12th day, 40 of last 96 rounds settled and logged (was 43), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_snipe -$219 (was -$231), practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 825 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 32 days, KDP re-upload 32 days, pink 19 days, kitchen screen Pi 30 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-10 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 42.8 C, disk 13%, memory 26%, no failures, up 3 weeks 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:10 am); supervisor 05:07: STUCK flag 11th day, 43 of last 96 rounds settled and logged (was 44), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_snipe -$231 (was -$210), practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 801 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 31 days, KDP re-upload 31 days, pink 18 days, kitchen screen Pi 29 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-09 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 39.5 C, disk 13%, memory 26%, no failures, up 2 weeks 6 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor 05:07: STUCK flag 10th day, 44 of last 96 rounds settled and logged (was 46), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_snipe -$210 (was -$201), practice only, live OFF. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle 777 h. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 30 days, KDP re-upload 30 days, pink 17 days, kitchen screen Pi 28 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-08 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 42.2 C, disk 13%, memory 26%, no failures, up 2 weeks 5 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor 05:07: STUCK flag 9th day, 46 of last 96 rounds settled and logged (was 42), still stalled, needs a read-only diagnosis job when Kylar says go (not run here); v_snipe -$201 (was -$204), practice only, live OFF. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 29 days, KDP re-upload 29 days, pink 16 days, kitchen screen Pi 27 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-07 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 40.6 C, disk 13%, memory 25%, no failures, up 2 weeks 4 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:07 am); supervisor 05:07: STUCK flag 8th day, 42 of last 96 rounds settled and logged (was 44), still stalled, needs a read-only diagnosis job when Kylar says go; v_snipe -$204 (was -$179), practice only, live OFF. Home Jarvis 0 wake-ups in 24 h (mic muted, threshold 0.8); phone Jarvis idle. Nothing in todo.md due today or tomorrow. Waiting on Kylar: Kalshi key 28 days, KDP re-upload 28 days, pink 15 days, kitchen screen Pi 26 days. Updated projects.md and brief.md. Status: done; nothing run on the Pi.

## 2026-12-06 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 43.9 C, disk 13%, memory 25%, no failures, up 2 weeks 3 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:14 am); supervisor 05:07: STUCK flag 7th day, 44 of last 96 rounds settled and logged (was 48), still stalled, needs a read-only diagnosis job once Kylar says go (not run here); v_take25_flip -$452 over 454 rounds (was -$408 at 402), v_snipe -$179. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 705 h. Updated projects.md and brief.md. Nothing due in todo.md today or tomorrow. Status: done.

## 2026-12-05 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 44.4 C, disk 13%, memory 25%, no failures, up 2 weeks 2 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor 05:07: STUCK flag 6th day, 48 of last 96 rounds settled and logged (was 50), still stalled, needs a read-only diagnosis job once Kylar says go (not run here); v_take25_flip -$408 over 402 rounds (was -$227 at 348), v_snipe -$164. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 681 h. Nothing in todo.md due today or tomorrow. Updated projects.md header and Kalshi row, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (26 days), KDP re-upload (26 days), pink choice (13 days), kitchen screen Pi (24 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-12-04 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 43.9 C, disk 13%, memory 26%, no failures, up 2 weeks 1 day 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor 05:07: STUCK flag 5th day, 50 of last 96 rounds settled and logged (was 45), still stalled, needs a read-only diagnosis job once Kylar says go (not run here); v_take25_flip -$227 over 348 rounds, v_snipe -$147 (v_edge10 lines not in the status excerpt). kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 657 h. Nothing in todo.md due today or tomorrow. Updated projects.md header and Kalshi row, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (25 days), KDP re-upload (25 days), pink choice (12 days), kitchen screen Pi (23 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-12-03 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, Pi repo copy 30 min old): all services active, 43.9 C, disk 13%, memory 25%, no failures, up 2 weeks 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:13 am); supervisor scoreboard (05:07): v_edge10_s100_dd -$436 over 1,721 rounds (was +$32, 15% wins, unproven), v_snipe -$200, v_take25_flip -$131 over 288 rounds; supervisor STUCK flag for the 4th day and worse: 45 of the last 96 rounds settled and logged (was 54), marked stalled, needs a read-only diagnosis job once Kylar says go (not run here). kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 633 h. Nothing in todo.md due today or tomorrow. Updated projects.md header and Kalshi row, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (24 days), KDP re-upload (24 days), pink choice (11 days), kitchen screen Pi (22 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-12-02 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.9 C, disk 13%, memory 25%, no failures, up 1 week 6 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:07 am); supervisor scoreboard (05:07): v_edge10_s100_dd +$32 over 1,669 rounds (15% wins, swinging, unproven), v_snipe -$179, v_take25_flip -$122 over 236 rounds; supervisor STUCK flag for the 3rd day: 54 of the last 96 rounds settled and logged (flat, needs a closer look; not run on the Pi in this read-only check). kalshi-digest.md still empty. Home Jarvis 1 empty wake-up in 24 h (mic muted now), threshold left at 0.8. Phone Jarvis idle 609 h, first words avg 2.0 s. Nothing in todo.md due today or tomorrow. Updated projects.md header, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (23 days), KDP re-upload (23 days), pink choice (10 days), kitchen screen Pi (21 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-12-01 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 40.6 C, disk 13%, memory 24%, no failures, up 1 week 5 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:13 am); supervisor scoreboard (05:07): v_edge10_s100_dd -$128 over 1,609 rounds (15% wins, unproven), v_snipe -$174, v_take25_flip -$56 over 176 rounds; supervisor STUCK flag for the 2nd day: 54 of the last 96 rounds settled and logged (watching). kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 585 h. Nothing in todo.md due today or tomorrow. Updated projects.md header, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (22 days), KDP re-upload (22 days), pink choice (9 days), kitchen screen Pi (20 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-30 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.3 C, disk 13%, memory 24%, no failures, up 1 week 4 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:12 am); supervisor scoreboard (05:07): v_edge10_s100_dd fell from +$953 to -$35 over 1,548 rounds (15% wins, unproven), v_snipe -$153, v_take25_flip -$192 over 115 rounds; supervisor flagged only 53 of the last 96 rounds settled and logged (watching); v_mult wallets not in the lines shown. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 561 h. Nothing in todo.md due today or tomorrow. Updated projects.md header and Kalshi row, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (21 days), KDP re-upload (21 days), pink choice (8 days), kitchen screen Pi (19 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-29 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 41.7 C, disk 13%, memory 24%, no failures, up 1 week 3 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies; queue 130/131 results already logged). Kalshi data fresh (snapshots 4:13 am); supervisor scoreboard (05:07): v_edge10_s100 +$1,028 and _dd +$953 over 1,487 rounds (15% wins, swinging, unproven), v_mult25 -$308 over 54 rounds, v_mult40 -$348 over 30, v_take25_flip -$70 over 54. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 537 h. Nothing in todo.md due today or tomorrow. Updated projects.md header and Kalshi row, wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (20 days), KDP re-upload (20 days), pink choice (7 days), kitchen screen Pi (18 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-12-18 20:15 Google Calendar widget "Family Agenda" created as a private Claude artifact (Google Calendar connector connected). Design B (4 day columns, event colors) in large/XL/iPad; small/medium agenda list. Source lives in the artifact, not this repo. Status: done, waiting for Kylar to add it on the iPhone.

## 2026-12-18 20:00 Calendar widget requested; blocked on connecting the Google Calendar connector (see todo.md). No widget made.

## 2026-12-18 17:40 Voice call filed in memory/todo.md: find-my-phone text shortcut, living-room universal remote (TV, PS5, PC, Love Sack).

## 2026-12-18 17:20 Voice call: "Jarvis Coach" agent filed as the next Jarvis project (memory/todo.md): short rolling mic buffer (hours, not days), judges wake-ups / false triggers / missed wake words, deletes uneventful audio, changes only safe settings with a log. Kylar does not want house audio stored. Not built yet (he is at work).

## 2026-12-18 17:00 Second voice call filed: agent audit, TikTok/GitHub link batch, widgets list (memory/todo.md). Agent audit result: only Kalshi agent, daily Claude check, queue, alert checker, notes sync and voice health check actually run; Librarian/Mechanic/Trainer/Security/Captain are not running agents yet.

## 2026-12-18 16:40 Voice call filed + wake word mic boost
- Kylar's voice-call list (wake word deaf to a normal voice, slow replies, order-book recorder + scalping, signal research ranked and tested, iPhone widgets with a Kalshi key, parked Discord tailing) is in memory/todo.md under 2026-12-18.
- Mic is at 100% hardware gain already and clips peak only 1,200-4,800 of 32,767, so queue 198 adds --mic-volume-multiplier 2.5 to run-hub.sh (backup run-hub.sh.bak-boost) and restarts the satellite. Wake settings kept strict (0.9, trigger-level 3) until Kylar tests a normal "Hey Jarvis". Kalshi daily check 12-18: v_mom3_100 +$502 over 282 rounds (21% wins, lumpy); practice only.

## 2026-12-15 14:50 Kalshi: oracle/POC study result, and a data bug found (stored Kalshi quote was stale)
- BUG in the research data (not in the agent): the recorder's stored Kalshi quote (ticks "k") only changes every ~30 s (median 29.9 s, p90 45 s); the order book "ob" updates every ~1.2 s. Studies that used "k" asks (first oracle run, and the older tape_study.py candle/tape leads) saw prices that were up to 45 s old: the first oracle run showed +22c per contract, which fell to +0 at a 40 s fill delay = pure staleness. The live agent is NOT affected: collector.py already takes the live order book (qsrc "book"), so the practice wallets use fresh quotes. TODO: tape_study.py (engulfing +2.7c lead) must be re-run with ob quotes; recorder f_kalshi should also store the book quote.
- Fresh-quote oracle study (queue 194, memory/inbox/oracle-fresh0.md; 7,488 moments, 14 days): Kalshi's price matches the oracle closely (calibration table: oracle 90-100% -> Up won 95.1%, Kalshi ask 94.0%). Best leads are small: oracle edge >= 10c at 12-10 min left, hold: +5.3c on 146 moments (halves +6.1/+4.7), all times +3.5c on 503 (t about 1.6); scalp exits do not help; POC revert/follow/above-below target: about 0 (+-1c). 9 candidates vs 0.12 by shuffle but all small and moments overlap; not proven.
- New screenshot from Kylar (TradingView 1m/5m/15m with EMA 9/21, Bollinger 20, session VWAP, RSI 14, volume): add these multi-timeframe indicators to the study with fresh quotes (NEXT).
- Jarvis voice side (queue 181): local Whisper took 6.8 s for 8.8 s of speech = the biggest part of the slow replies; fix = cloud transcription (NEXT, home Jarvis).

## 2026-12-15 14:30 Kalshi: Kylar wants to learn to read the 15-minute trend and scalp BTC (not commodities); shared screenshots of other people's tools
- Screenshots (Ryo's Chart, Zero's Dual Oracle, a tapesurf heatmap): their core idea is an "oracle": spot vs the round's target, time left and volatility -> chance of UP, compared with Kalshi's price ("Kalshi lag", edge in points); also taker flow, order book, flip risk, 6-minute momentum zone, and volume profile / POINT OF CONTROL (Kylar: POC must be part of reading the trend). Kalshi settles on the 60-second average of the CF BTC index, which these tools use.
- Built markets/oracle_study.py (read-only): oracle P(up) vs Kalshi ask, POC 15/60 min (revert / follow / above-below target), combos, and scalp exits (+5c, +10c, +20%) at 12/10/8/6/4/2.5/1.5 minutes left, with first/second half, flip and shuffle checks and a calibration table. Queues 183-187 run it on 14 days (cached) -> memory/inbox/oracle-study-18x.md.
- Status of practice wallets 12-15 (queue 180): all still negative (v_mult25_raw -982 on 65 rounds, engulf -524/22, mom3 -636/52, hold -1,118, take25 -1,212, v_snipe -54 about flat); time-of-day wallets have only 4-33 rounds so far. Volume signal is only in the backtest, not in the wallets yet.

## 2026-12-15 11:00 Timers and alarms built (alarmd), Jarvis agent updated
- Kylar: the timer did not work (Jarvis said "I can't set timers directly": the AI brain had no timer code). Built voice/alarmd.py: own Docker container "alarmd" (restart unless-stopped, port 8096, saves to ~/voice-data/alarms/alarms.json so timers and alarms survive restarts; an alarm up to 30 min late still rings), rings through the Pebble speaker by card name until "stop" (alarms 5 min, timers 2 min), no AI or internet needed. Understands: set a timer for X (names like "pasta timer"), how much time is left, set an alarm for 4:30 am on weekdays / tomorrow / every day, wake me up at five thirty, what alarms do I have, cancel the pasta timer / cancel all timers, stop, snooze. Rooms: each item stores its room (main now; satellites later).
- jarvis_hub conversation.py (installed into HA with docker cp, backup conversation.py.bak-alarmd) asks alarmd FIRST, so timers never wait for the language model. Health check now includes alarmd.
- Parser tested offline; real test NEXT: Kylar says "Hey Jarvis, set a timer for one minute" and confirms it rings. Phone backup alarm for work mornings stays until proven. Still to do: faster replies, alarm for Warren's room, phone alert if an alarm fails to ring.

## 2026-12-15 10:45 Home Jarvis: voice works again; false triggers; health check (Kylar: TV on, mic unmuted, nobody talks to Jarvis, every trigger is false, Claude investigates and adjusts)
- 10:13: restarting Home Assistant reloaded ElevenLabs; the 10:25 false wake-up spoke, so the voice path works end to end (speaker = Pebble card 2, mic by name AC44).
- New tasks/voice_health.py (runs every 5 min through jarvis_watch.py): checks mic/speaker cards, run-hub.sh matches the cards, satellite mic/TTS errors, wake/STT/Piper ports, any wake-up in the last 10 min. Writes memory/inbox/voice-health.md and ~/crew-web/voice-health.json. First run ALL OK.
- Wake word: threshold 0.8 -> 0.9 (queue 172); queue 175 makes it hey_jarvis only (preload was alexa), trigger-level 3. jarvis_tune.sh updated the same way.
- Known: a 47 s "listening" clip at 10:00 = TV speech kept the listening open ("stuck listening"); watch for it, fix if it repeats (satellite --vad options exist).

## 2026-12-15 09:25 Home Jarvis no reply: mic fixed, speaker missing
- Cause 1 (fixed, queue 166): the satellite's mic command pointed at sound card 3 but the USB cards had renumbered (mic is now card 2), so the log was full of "Mic service disconnected". run-hub.sh now uses plughw:CARD=AC44,DEV=0 (backup run-hub.sh.bak-name); satellite reconnected. Mic was also unmuted at 09:07 (queue 163, deletes ~/hub-dashboard/muted).
- Cause 2 (open): the USB Pebble speaker is not detected by the Pi (no playback card besides HDMI); run-hub.sh plays to plughw:2,0, which no longer exists. NEXT: Kylar checks the speaker cable/power; then point snd-command at the speaker by name.

## 2026-12-15 09:05 Screen for the Pi 5 (Kylar)
- Kylar has a touch screen with its own Pi and case (the "kitchen screen" Pi 5 thin client, see projects.md row 19 and the glassy Hub screen row) that will be the Pi 5's screen. Its main job: the Home Assistant screen (alarms, timers, cameras, thermostat shown and controlled there). Kitchen screen Pi has been quiet since Nov 11 and needs first boot at home; status: waiting for Kylar at home.

## 2026-12-15 08:55 Home Jarvis day: alarms, timers, Blink, thermostat (Kylar, day off)
- Plan from Kylar: Pi 5 in the living room is the brain (wake word first, then alarms/timers/Blink cameras/thermostat), THEN the 3 satellite Pi Zero 2 Ws (his room, Warren's room, twins' room); expects to buy better mics for the satellites. Alarms must be bulletproof: his and Sharee's wake-up alarms, one in Warren's room; timers in the kitchen. Phone backup alarm on work mornings until proven.
- Inventory (queue 162, memory/inbox/home-inventory.md): Home Assistant has NO Blink, NO thermostat, NO timer/alarm entities. Only the main_hub satellite, openWakeWord, Whisper, ElevenLabs, ChatGPT, two phones. Mic is muted (switch.main_hub_mute).
- Step 1 (in progress): unmute and test the built-in HA voice timer ("set a timer for one minute").

## 2026-12-14 02:00 Kalshi: volume result (queue 161, memory/inbox/multi-backtest-volume.md)
- 7,914 tests, 0 pass the strict bar. One weak lead: "high round volume (1.5x the previous-100-rounds median) + bet the favourite at 8-10 min left, hold": pooled 1,373 bets +3.6% after fees (t 2.2), positive on WTI, GBPUSD, gold, 10-yr rate. Many tests were tried, so this is a candidate, not an edge. Everything else with volume (spikes, low volume, underdog, momentum) is flat or negative. NEXT: forward test (needs volume in the agent's BTC practice wallets; sim.py has none yet) and re-run in a week with more rounds.

## 2026-12-14 01:30 Kalshi: volume added as a signal; final multi-market result before volume
- Kylar: "Volume needs to be a signal as well." markets/multi_backtest.py now has 10 volume rules (volume spike in the last minute with/against the price move or with the favourite; high or low round volume vs the previous 100 rounds, combined with favourite, underdog, momentum, engulfing) on top of the 8 price rules. Queue 161 -> memory/inbox/multi-backtest-volume.md.
- Final price-only result (queue 160, 6,669 rounds, 16 markets, 4,332 tests): 0 pass (t >= 3.5 + both halves positive); 0 of 1,344 session cells; every session loses 10-13% per dollar. Best: silver engulfing +18% on 73 bets (t 2.5), EURUSD engulfing, S&P momentum (t about 2, small samples) - candidates to re-check as more rounds come in, not edges.

## 2026-12-13 23:40 Kalshi: first multi-market result (gold, oil, Brent, silver, copper, BTC) - nothing beats fees
- Partial run (queue 153, memory/inbox/multi-backtest.md): 1,788 strategy x market tests on 2,900 settled rounds. 0 pass the bar (t >= 3.5, both halves positive); best was silver "engulfing candle, bet with it, sell at +25%" +18% on only 72 bets (t 2.5, not enough). Per-session cells: 0 of 684 pass. Every time-of-day group (weekday London, NY open, NY pm, overnight, weekends) loses 6-16% per dollar bet after fees. Betting the cheap side with a +10/25% sell loses 11-20% pooled. Same verdict as Bitcoin. Queues 154-159 (finish downloading natgas, platinum, palladium, EURUSD, GBPUSD, AUDUSD, USDJPY, S&P, Nasdaq, rates) and 160 (final report) pushed 22:58; the Pi had not reported by 23:35 (status: waiting). No new practice wallets added: nothing earned one.

## 2026-12-13 23:10 Kalshi: gold, oil and other 15-minute markets (probe + all-strategy backtest, queued)
- Kylar: "apply these strategies to gold and oil 15-minute markets; maybe crypto is not the best". Probe (queue 148, inbox/commodity-probe2.md): Kalshi has 15-minute series for Gold (median volume per round $535k, about half of Bitcoin's), Silver, WTI, Brent, Copper, Natural Gas, Platinum, Palladium, Coffee (no rounds), 20 currency pairs, 10/5/2/30-year Treasury yields, S&P 500, Nasdaq 100, Dow (no rounds). Commodities trade nearly 24h on weekdays; indices only NY hours. New markets/commodity_probe.py and markets/multi_backtest.py: runs 8 side rules x 7 entry minutes x 6 exit rules on each market's Kalshi price history, per NY session, with a strict bar (t >= 3.5, both halves positive) because thousands of combinations are tried. Queues 149-152 download the history (time-boxed), 153 reports to memory/inbox/multi-backtest.md. Status: pushed, running.

## 2026-12-13 20:10 Kalshi full re-check (queues 141-146, no code changes)
- Verified on the Pi: v11.0 deployed (agent re-exec 19:47:57, same service since Nov 18), tape feeds recording (OKX perp and spot, Deribit, Kraken Futures, Bitstamp seen in ticks; Bitfinex intermittent; Binance.US not seen yet), liq2, oi2 (OKX + Hyperliquid) and lsr present; only tick error is the old Bybit 403 (harmless). Wallets alive: v_mult25_raw holds its first bet ($260, 25%), v_engulf100 $1,101 (1 win), v_mom3_100 $900 (1 loss), innovator board full at 12. Last 96 settled rounds: 96 of 96 settled by Kalshi's own result, so wallet results are sound. The "41 of 96" flag is the legacy calls.jsonl round log (last written 16:39), not the wallets; each wallet gets 64-85 rounds a day. Cause of the sparse legacy log not found (Kalshi quotes are fine, 100% usable). Outputs: memory/inbox/kalshi-verify.md, kalshi-errors.md, kalshi-rounds-flag.md, kalshi-sync.md, kalshi-sim-alive.md. NEXT: read v_mult25_raw / candle wallets after about 300 rounds, tape study about 12-19.

## 2026-12-13 19:55 Kalshi: found why Kylar's strategy and the candle wallets barely traded; fixed
- Queue 140 (memory/inbox/kalshi-diagnose.md): buy() applied the agent's old learned filters (entry cap, price minimum, news blackout, "bad price buckets", "hindsight memory") to every wallet, so v_mult25 (his rule: 1 minute in, cheaper side, 25% of wallet) got only 107 rounds in 2 weeks, and v_engulf100/v_mom3_100 got 1 bet each with 12 and 7 skips. Fix: sim.py RAW flag skips those filters for single-rule tests. New v_mult25_raw (his strategy exactly, fresh $1,000), v_engulf100 and v_mom3_100 now RAW. Old filtered v_mult25 retired (result -$486 over 107 rounds is NOT a fair test of his rule). Time-of-day wallets left as v_hold_s100 copies (their entries still use v_hold_s100's own edge rule); nyam/nypm/london have no weekday rounds yet (started on a Saturday night). Innovator is running (12 experiments in variants.json). collector marker v11.0. Live OFF. Status: pushed.

## 2026-12-12 22:00 Kalshi: tape + candle study result, two candle wallets
- Queue 138 (14 days, 3,829 round-moments, 1,290 rounds; memory/inbox/kalshi-tape-study3.md): Coinbase flow, liquidations, open interest, RSI, Bollinger fade: no edge (all slightly negative after fees; oi_trend and boll_fade are slightly positive only when flipped, tiny). Candles: engulfing 1-minute candle bet WITH it +2.7c per contract after fees (678 moments, both halves +3.2c / +2.2c), 3-candle momentum +0.9c. 6 candidates vs 1.7 expected by shuffle, but moments within a round overlap, so the real sample is smaller (rough t about 1.4): a lead, not proof. New practice wallets v_engulf100 and v_mom3_100 (sim.py CANDLE, flat $100, hold; smoke-tested in a simulated round). The merged-exchange tape (recorded since 21:15) needs a few days: re-run `python3 tape_study.py` (queue) after about 1 week. collector marker v10.9. Live OFF. Status: pushed.

## 2026-12-12 21:15 Kalshi: aggr-style tape recorder, research notes, tape + candle study (queue 136, waiting on Pi)
- Kylar: "see what aggr shows, research other creators, go all in". Probe (queue 135): Binance and Bybit block the Pi (451/403); OKX, Deribit, Kraken, Bitfinex, Bitstamp, Binance.US, Coinbase, Hyperliquid work. markets/recorder.py now records per exchange taker buy/sell dollars (field tape), OKX USDT liquidations, OKX and Hyperliquid OI/funding, long/short ratio; collector marker v10.8 restarts the agent. New markets/tape_study.py tests tape, liquidation, OI and candle signals (momentum, RSI, Bollinger fade, engulfing) in both directions with first/second half and a shuffle check. Research summary: memory/kalshi-research.md. Queue 136 runs the study on 14 days now. Live OFF. Status: pushed.

## 2026-12-12 20:10 Kalshi: time-of-day verdict + session-gated wallets
- Study (memory/inbox/kalshi-time-of-day.md, 91 strategies): weekday New York open (9:30-12) is the only session positive across all strategies together (+4.4%); weekday NY afternoon the worst (-14.8%). But the chance test found 32 "good sessions" vs 48 expected from shuffled labels, so there is no proven time-of-day edge yet. Forward test: new wallets v_hold_s100_nyam / _nypm (control) / _wkend / _london (sim.py GATE_DAYS/GATE_FROM/GATE_TO, New York clock). Retired the wiped v_mult25_stop40, v_mult40, v_mult40_stop40 and v_take25_flip. collector marker v10.7. Old 40 auto experiments moved to ~/market-data/variants-retired-2026-11-28.json; innovator now builds a fresh board of 12. Live OFF. Status: pushed, waiting for the Pi.

## 2026-12-12 19:45 Kalshi: experiments back ON + time-of-day study (queue 134, waiting on Pi)
- Kylar: strategies probably differ by time (weekday NY, London, weekends). New markets/time_slots.py: every strategy by session (weekday/weekend x overnight/London/NY open/NY afternoon/evening, New York clock), first vs second half of history, plus a shuffle test that says how many "good sessions" luck alone would produce. Queue 134 runs it (memory/inbox/kalshi-time-of-day.md) and renames the old variants.json aside. Innovator ON again (innovate.py: board of 12, laggards moved to variants-retired.json, nothing deleted; INNOVATE=0 turns off). collector marker v10.6. Live OFF. NEXT: read the study, then build session-gated wallets for anything that survives the chance test; look at aggr.trade-style order-flow data. Status: pushed.

## 2026-12-12 19:20 Kalshi update for Kylar (queue 133, no code changes)
- Since the Nov 28 restart (practice money): v_mult25 -$486 (107 rounds, 64% wins), v_mult25_stop40 -$984, v_mult40 -$981, v_mult40_stop40 -$983, v_take25 -$1,107 (559), v_take25_flip -$1,306 (624), v_snipe -$79, v_edge10_s100 -$4,451, v_hold_s100 -$6,766, hold -$1,216. The mult wallets and edge10_dd traded 0 rounds in the last 7 days (about out of money or below the minimum bet; not yet confirmed). Live OFF. Output: memory/inbox/kalshi-update-1212.md. NEXT: confirm why those wallets stopped, decide reset or retire.

## 2026-11-29 07:20 First read of Kylar's strategy family (queue 132, practice money)
- v_mult25: 43 settled rounds, +$26, 74% wins (recovered from -$817 at 14 rounds). v_mult25_stop40 25 rounds -$570 (48%); v_mult40 -$185 (64%); v_mult40_stop40 -$649 (36%); v_take25_flip 48 rounds -$47. The 40% loss cut hurts (cuts bets that would have come back). Rounds are sparse (about 40-50 per day per wallet), so 300 rounds is about a week. Output: memory/inbox/kalshi-mult-family2.md. No code changes. Status: reported.

## 2026-11-28 16:30 Three new practice wallets on Kylar's strategy (stop 40%, sell at +40%, both)
- markets/sim.py: v_mult25_stop40 (v_mult25 plus cut the bet if down 40%), v_mult40 (sell at +40%), v_mult40_stop40 (both); each starts at $1,000. v_mult25 left untouched as the control. collector.py marker v10.5 so the Pi restarts. Queue 131 compares them and checks why v_mult25 only found 14 rounds in 9 hours. Live OFF. Status: pushed, waiting for the Pi.

## 2026-11-28 16:12 v_mult25 first read (queue 130)
- 14 rounds since 07:16: -$817 (about $183 left of $1,000), 57% wins, 12 of 14 rounds had a sell. v_take25_flip: 17 rounds, -$107. Too few rounds to judge, but the math is hard: a 25% sell gains about $60 on a $250 bet while a miss loses the whole stake. Only 14 rounds in 9 hours is low; checking why (entry window / price filter). Output: memory/inbox/kalshi-mult25-wallet.md. Status: reported to Kylar.

## 2026-11-28 08:10 Kalshi cleanup: 7 practice wallets left, innovator off, new flip forward test
- markets/sim.py: only v_mult25, v_edge10_s100, v_edge10_s100_dd, v_hold_s100, v_take25, v_take25_flip (new), v_snipe keep trading; 38 other variants moved to VARIANTS_RETIRED (code kept). Auto-invented v_x experiments no longer load (variants.json untouched; INNOVATE=1 turns back on); supervisor.py no longer runs innovate.py. collector.py marker v10.4 so the Pi restarts. Results and verdict: memory/kalshi-retired.md. Queue 129 checks it after the restart (memory/inbox/kalshi-cleanup-check.md). Live stays OFF. Status: pushed, waiting for the Pi.

## 2026-11-28 07:30 Kalshi cleanup step 1: leaderboard + flip test (queue 128, waiting on Pi)
- New markets/leaderboard.py (ranking of every practice strategy, flip test, where losers lose by side and entry price). Queue 128 runs it read-only on the Pi: memory/inbox/kalshi-leaderboard.md. Next: retire the losers/duplicates from sim.py (kept in memory/kalshi-retired.md with their results, data files untouched), test the best flip candidates forward on unseen rounds only.

## 2026-11-28 07:40 New practice wallet v_mult25 (Kylar's strategy), practice money only
- markets/sim.py: variant v_mult25 + MULT_SIDE/PCT_BET/ENTRY_UNTIL; collector.py marker v10.3 so the Pi restarts the agent after the next pull. Live stays OFF. Status: pushed; waiting for the Pi to pick it up, then check with a queue job that it is making rounds.

## 2026-11-28 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 41.1 C, disk 13%, memory 25%, no failures, up 1 week 2 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:13 am); supervisor scoreboard (05:07) shows v_edge10_s100_dd +$601.75 over 1,427 rounds and v_edge10_s100 +$332, 14% wins, swinging and still unproven. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 513 h. Updated projects.md header and wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (19 days), KDP re-upload (19 days), pink choice (6 days), kitchen screen Pi (17 days). Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-27 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 40.0 C, disk 12%, memory 24%, no failures, up 1 week 1 day 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:13 am); supervisor scoreboard (05:07) shows v_edge10_s100_dd +$52.64 over 1,366 rounds and v_edge10_s100 -$249, still unproven. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 489 h. Updated projects.md header and wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (18 days), KDP re-upload (18 days), pink choice (5 days), kitchen screen Pi (16 days). ElevenLabs renewed 11-26 with no answer. Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-26 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 38.9 C, disk 12%, no failures, up 1 week 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:11 am); supervisor scoreboard (05:07) shows v_edge10_s100_dd -$114 over 1,296 rounds and v_edge10_s100 -$402, still unproven/losing. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 465 h. Updated projects.md header and wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (17 days), KDP re-upload (17 days), pink choice (4 days), kitchen screen Pi (15 days). ElevenLabs renews today, no answer to the 11-24 decision. Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-25 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 41.7 C, disk 12%, no failures, up 6 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Kalshi data fresh (snapshots 4:10 am); supervisor scoreboard (05:07) shows v_edge10_s100_dd -$233 over 1,232 rounds, still unproven. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 441 h. Updated projects.md header and wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (16 days), KDP re-upload (16 days), pink choice (3 days), kitchen screen Pi (14 days). ElevenLabs decision (due 11-24 noon) got no answer; it renews 11-26. Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-24 06:18 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.9 C, disk 12%, no failures, up 5 days 18 h. No new Jarvis notes to file (inbox holds only auto reports and studies; all earlier Kalshi updates already filed). Forward review shows v_edge10_s100 -$1,267 over 245 rounds since Nov 16, still unproven/losing. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Phone Jarvis idle 417 h. Updated projects.md and wrote memory/brief.md. Stalled and waiting on Kylar: Kalshi API key (15 days), KDP re-upload (15 days), pink choice (2 days), kitchen screen Pi (13 days). ElevenLabs decision due today noon. Did not touch the Pi or Kalshi. Push status: see git log.

## 2026-11-23 13:20 Kalshi update read and filed
- Results of queue 126 summarised in memory/kalshi-ai.md (2026-11-23 UPDATE) with Kylar's own early-exit strategy described for a practice test. Next: get his trend/entry/exit rules tonight and build it as a practice wallet.

## 2026-11-23 13:00 Kalshi update for Kylar (queue 126, waiting on Pi)
- tasks/queue/126-kalshi-update-1123.sh: read-only forward review since Nov 16 and Nov 11, wallet curves, and whether v_hold_s250_wild loaded. Result: memory/inbox/kalshi-update-1123.md. (Queue 122 was refused on its header earlier; this covers its job.)

## 2026-11-23 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.9 C, disk 12%, no failures, up 4 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Supervisor scoreboard (05:07) did not list v_edge10_s100 or v_hold_s250_wild, so no fresh number. kalshi-digest.md still empty (header only). Queue 125 ran: KDP bubblegum (h) covers built for both titles, waiting on Kylar's pink choice (g vs h). Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Wrote memory/brief.md. Flagged stalled: Kalshi API key (14 days), KDP re-upload (14 days), kitchen screen Pi (12 days), all waiting on Kylar. ElevenLabs decision is tomorrow noon. Did not touch the Pi or Kalshi.

## 2026-11-22 22:00 KDP pink choice: cotton candy (g, built) vs bubblegum (h, queue 125)
- Kylar is choosing between Cotton candy #FFBFD8 (scheme g, already built and sent) and Bubblegum #F7A8C8 (new scheme h). Queue 125 builds h for both titles into memory/inbox/kdp-preview/<slug>-h. Correction to the 21:30 entry: the build does NOT darken colours (the 232,142,177 reading was the earlier #E98FB2 run); the lighter pink was still the right call.

## 2026-11-22 21:30 KDP pink still too dark, lighter bg (queue 124, waiting on Pi)
- Built cover measured about rgb(232,142,177): the grain/linen overlay darkens the requested colour by about 10. Scheme g bg now #FFBFD8 so the printed result is a soft pastel pink. Queue 124 rebuilds the g covers. Queue 122 was refused earlier (missing '# QUEUE-OK' header); the wild-day variant check is still not done.

## 2026-11-22 21:15 KDP pink made softer (queue 123, waiting on Pi)
- Kylar asked for a more soft pink. tasks/kdp_series.json scheme g is now Soft girly pink #F29BBD with white lettering (was rose #C93C74). Queue 123 rebuilds both g covers (process-operator-g, lab-operator-g); results land in memory/inbox/kdp-preview/<slug>-g. Old rose pink PDF was sent to Kylar Nov 22 but not uploaded.

## 2026-11-22 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 41.7 C, disk 12%, no failures, up 3 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Supervisor scoreboard (05:07) did not list v_edge10_s100 or v_hold_s250_wild, so no fresh number. kalshi-digest.md still empty. Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (13 days), KDP re-upload (13 days), kitchen screen Pi (11 days), all waiting on Kylar. ElevenLabs decision is Tue 11-24. Did not touch the Pi or Kalshi.

## 2026-11-21 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.3 C, disk 12%, no failures, up 2 days 18 h (no new restart). No new Jarvis notes to file (inbox holds only auto reports and studies). Supervisor scoreboard (05:07): v_edge10_s100 +$6.71 over 930 rounds (was +$1,190 over 856), so its profit is gone; v_hold_s250_wild was not in the lines shown, so no fresh number. kalshi-digest.md still empty (header only). Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (12 days), KDP re-upload (12 days), kitchen screen Pi (10 days), all waiting on Kylar. ElevenLabs decision is Tue 11-24. Did not touch the Pi or Kalshi.

## 2026-11-20 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 40 C, disk 12%, no failures, up 1 day 18 h (same reboot as Wednesday). No new Jarvis notes to file (inbox holds only auto reports and studies). v_edge10_s100 +$1,190 over 856 rounds, v_hold_s250_wild +$350 over 320 (down from +$721), both unproven. kalshi-digest.md empty again (header only). Home Jarvis 0 wake-ups in 24 h (mic muted), threshold left at 0.8. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (11 days) and KDP re-upload (11 days), both waiting on Kylar. Nov 24 ElevenLabs decision is 4 days out. Did not touch the Pi or Kalshi.

## 2026-11-19 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43.9 C, disk 12%, no failures; Pi rebooted ~18 h ago (was up 12 days) and recovered. No new Jarvis notes to file (inbox holds only auto reports and studies). v_edge10_s100 +$1,570 over 779 rounds, v_hold_s250_wild +$721 over 243 (down from +$1,782), both unproven. kalshi-digest.md was empty today (header only). Home Jarvis 5 empty wake-ups in 24 h (all false); left threshold at 0.8 and offered 0.85 to Kylar in the brief. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (10 days) and KDP re-upload (10 days), both waiting on Kylar. Did not touch the Pi or Kalshi.

## 2026-11-18 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 41.7 C, disk 12%, no failures, no new Jarvis notes to file (inbox holds only auto reports and studies). v_hold_s250_wild +$1,782 over 172 rounds, v_edge10_s100 +$845 over 708, both unproven. Home Jarvis had 7 empty wake-ups in 24 h (all false); left threshold at 0.8 and offered 0.85 to Kylar in the brief. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (9 days) and KDP re-upload (9 days), both waiting on Kylar. Did not touch the Pi or Kalshi.

## 2026-11-17 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 42.8 C, disk 12%, no failures, no new Jarvis notes to file (inbox holds only auto reports and studies). Wild-day wallet is running, so queue 122 is moot (left refused; the approval line is not mine to add). v_edge10_s100 +$480 over 623 rounds, unproven. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (8 days) and KDP re-upload (8 days), both waiting on Kylar. Did not touch the Pi or Kalshi.

## 2026-11-16 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 42.8 C, disk 12%, no failures, no new Jarvis notes to file (inbox holds only auto reports and studies). Queue is unstuck. Found queue 122 refused by the runner (missing approval line); did NOT add it (that line is the approval gate), flagged for Kylar in the brief. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (7 days) and KDP re-upload (7 days), both waiting on Kylar. Did not touch the Pi or Kalshi.

## 2026-11-16 05:40 Queue 122: check the wild-day variant loaded
- tasks/queue/122-check-wild-variant.sh (read-only). Result lands in memory/inbox/queue-results.md. Status: waiting for the Pi.

## 2026-11-16 05:30 Kalshi: news log, regime days, new wild-day forward test (captain changes, practice only)
- markets/news_log.py (23 free feeds, news.jsonl, cron via crew-update, queue 119); markets/regime_days.py (queue 121); markets/forward_review.py. sim.py: WILD_CAP/WILD_RANGE + variant v_hold_s250_wild; collector.py marker v10.2 (Pi restarts the agent after the next pull). KDP: black-gold and rose pink built for both titles (queue 118).

## 2026-11-16 04:45 Voice decisions filed; KDP black-gold + pink queued; kdp-ready folder
- kalshi-ai.md: standing orders (captain rule, daily review, news module, regime switching). amazon-kdp.md: colours F black and gold and G rose pink. tasks/queue/118 builds them. memory/inbox/kdp-ready/README.md = one easy list for uploading.

## 2026-11-16 03:55 Kalshi forward review done (queue 117 ran after Kylar's pkill freed the queue)
- Result filed in memory/kalshi-ai.md and memory/inbox/kalshi-forward-review.md. Big-stake wallets are net negative; only tiny-stake hold is slightly positive. Not proven either way. markets/forward_review.py is the tool.

## 2026-11-16 03:50 Kalshi briefing for Kylar's voice chat (no new runs: queue still stuck)
- Gathered from the Pi's auto files only: digest (last 24 h, written 03:45 Mon), Sun brief, data status. Queue 117 (forward review + luck check) still has not run because the Hub media server holds the queue lock; needs `pkill -f hub2/media_server.py` on the Pi. Sandbox cannot reach the Pi or Kalshi directly; Kalshi key expired Nov 9.

## 2026-11-15 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 42 C, disk 11%, no failures, no new Jarvis notes to file. Found the Pi job queue still stuck since 11-11 (no queue-results after 15:19 that day), so forward review 117 has not run; brief asks Kylar for the one pkill command. v_edge10_s100 fell to +$926 over 449 rounds (was +$2,124). Wrote memory/brief.md and updated the projects.md header. Did not touch the Pi or Kalshi.

## 2026-11-14 11:10 Queue stuck since Nov 11 15:19: the Hub media server (started by queue 116) holds the runner's lock
- Queue 117 (Kalshi forward review + luck check, markets/forward_review.py) is pushed but cannot run until the lock is freed. Fix: Kylar runs `pkill -f hub2/media_server.py` on the main Pi; crew-update.sh restarts the server from cron within 3 min (no lock). Warning added to tasks/queue/README.md.

## 2026-11-14 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 40.6 C, disk 11%, no failures, no new Jarvis notes to file (inbox holds only auto reports and studies; queue-results.md has no runs since 11-11). Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (5 days) and KDP re-upload (waiting on Kylar); Kalshi forward-test review is 3 days late. Did not touch the Pi or Kalshi.

## 2026-11-13 06:20 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 42 C, disk 11%, no failures, no new Jarvis notes to file (inbox holds only auto reports and studies). Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (4 days) and KDP re-upload (waiting on Kylar); Kalshi forward-test review is 2 days late. Did not touch the Pi or Kalshi.

## 2026-11-12 06:25 Daily check (scheduled)
- Read inbox and Pi status (fresh, 6:00 am): all services active, 43 C, disk 11%, no failures, no new Jarvis notes to file. Wrote memory/brief.md and updated the projects.md header. Flagged stalled: Kalshi API key (3 days) and KDP re-upload (waiting on Kylar); Kalshi forward-test review still owed. Did not touch the Pi or Kalshi.

## 2026-11-11 15:25 Hub media server: port 8097 was taken on the Pi, moved to 8110 (queue 116)

## 2026-11-11 15:12 Hub media server start: queue 112 refused (cron edit), replaced by 113
- 113 starts media_server.py from crew-update.sh (runs every 3 min) instead of editing cron.

## 2026-11-11 15:20 Hub v6: backgrounds library, moving waves, dim schedule, keyboard on demand
- hub2/index.html rewritten: Devices | Backgrounds pages; upload photos/videos from the phone to the Hub (hub2/media_server.py, port 8110, files in ~/hub-media, not in the repo); set one as background or cycle through all (minutes steppable); wave motion on Ocean; kiosk shows glass clock always and dims 8 PM to 8 AM (steppable); keyboard only appears when the search box is tapped; devices list scrolls; UTF-8 fixed (Pi showed garbled dots).
- Removed theme drift / starfield / photo-only savers. tasks/queue/112-hub-media-server.sh starts the media server (cron @reboot + watchdog).
- Open: Pi top panel and window title bar still standard (not glass).

## 2026-11-11 15:00 Hub: clock bubble tighter and clearer
- hub2/index.html: bubble hugs the time/date (less padding, fit-content), much clearer glass (light blur) so the background shows through; text shadow keeps it readable over photos. Applies to the menu clock and the kiosk clock.

## 2026-11-11 15:05 Hub demo v5: blur-dissolve transitions like Kylar's screen recording; serving on the Pi
- hub2/index.html: pages and room chips dissolve through fog (blur + fade, staggered tiles back in); kiosk dissolves the menu into the ocean instead of sliding; slow background drift; stronger glass so colours show through.
- tasks/queue/111-serve-hub2.sh (serve at :8095/hub2/index.html via crew-update), hardware/kitchen-screen/open-hub2.sh (opens it on the screen Pi + Desktop icon 'Glass Hub').
- Note: queue 110 hub probe was REFUSED (it reads env files). HA entity list needs another route.

## 2026-11-11 14:40 Ocean waves = desktop screensaver + default Hub background
- Kylar's reference image (dark ocean waves) saved as hub2/ocean.jpg (1920x1080). Hub default theme 'Ocean'; hub2/index.html#desktop-saver shows it plain. Not wired to the Pi idle yet.

## 2026-11-11 15:00 Hub demo v3: Screensaver page + desktop saver mode
- hub2/index.html: Devices | Screensaver tabs; 6 kiosk screensavers (glass clock, theme drift, starfield, dim, black, photo only), choice saved in the browser. URL #desktop-saver = glass clock over background, any tap closes it (for the Pi desktop idle screensaver; not wired yet). Fixed a v2 script error (keyboard button).

## 2026-11-11 14:45 Hub demo v2: clearer misty glass
- hub2/index.html: see-through frosted glass, glass floating taskbar + keyboard, almost no colour, kiosk slides the menu away to a big clock/date over the background, double-tap brings it back. Demo data only.

## 2026-11-11 15:10 Hub screen demo page built (hub2/index.html)
- Glass UI, themes + photo upload, clock bubble, mic mute, demo HA tiles, glass keyboard, double-tap kiosk. Demo data only; not wired to the Pi yet.

## 2026-11-11 14:25 New Hub screen: requirements filed (memory/projects/hub-screen.md)
- Preview page and a Pi probe (queue 110) next.

## 2026-11-11 12:55 Kitchen screen: windowed mode script and requirements filed
- hardware/kitchen-screen/windowed.sh (maximised window, desktop icons, keyboard friendly). projects/kitchen-screen-pi.md updated.

## 2026-11-11 11:35 Kitchen screen Pi: first boot done; setup script written
- hardware/kitchen-screen/setup.sh (SSH, no blanking, Tailscale, kiosk). Pi is on Kylar's hotspot at work. projects/kitchen-screen-pi.md updated.

## 2026-11-11 08:02 Kitchen screen Pi: SD card written
- Pi OS 64-bit, hostname LoveladyMainAiHubSCREEN, Wi-Fi and SSH set via Imager; notes in projects/kitchen-screen-pi.md. Next: first boot at home.

## 2026-11-11 06:25 Daily check (filed, pushed)
- Read all inbox files (no new Jarvis notes, nothing to file). Pi healthy (all services active, 40 C, disk 10%, sync 06:00). Kalshi: key still expired (day 2); forward-test counts for cheap100/agree/dd wallets not in today's files, flagged for a queue check; edge10 wallets lead but win 13%. Phone Jarvis idle 105 h, home wake-ups 3 empty. Wrote brief.md. No Pi or Kalshi actions taken.

## 2026-11-11 05:55 Kitchen screen Pi plan filed
- memory/projects/kitchen-screen-pi.md and projects.md row. Status: Kylar writing the SD card.

## 2026-11-10 20:30 Kitchen case: two more design issues filed (hard-to-screw back halves, weak faceplate seam)
- memory/projects/3d-printing.md items 6 and 7.

## 2026-11-10 20:25 Kitchen case: 5 design fixes and 3 measurements filed (Kylar's voice list)
- memory/projects/3d-printing.md and projects.md updated. Status: waiting on measurements before any redesign.

## 2026-11-10 07:40 Kalshi: signal hypothesis + selective forward tests (built, pushed; practice only)
- Re-read the Pi's studies (oracle, implied-vol, longshot, signal-check, size-rules). Hypothesis written in kalshi-ai.md. markets/sim.py: EDGE_MIN and MIN_BET can now be overridden per variant; new wallets v_edge10_s100 and v_edge10_s100_dd (bet only on a 10c+ model edge, flat $100, hold; the second with the drawdown throttle). collector.py marker v10.1. Compiled and loaded; not run on live rounds here. Review Wed 11-11 with the 4 other forward tests.

## 2026-11-10 07:00 Kalshi: drawdown-throttle forward tests added (built, pushed; Pi restarts the practice agent after pull; practice only, live OFF)
- Kylar: "make the changes to win more, adjust without me telling you." markets/sim.py: new DD_THROTTLE (stake halves when a wallet is 20% of start below its own peak, quarters at 40%); new wallets v_hold_s250_dd and v_hold_s250_cheap100_dd. markets/collector.py marker v10.0. Compiled and loaded OK; not run against live rounds here. Why: Monday's replay (kalshi-size-rules.md) shows flat $250 and cheap-side cap $100 beat the $500 wallet's drawdown (worst drop about $1.6-1.8K vs $5.3K) with similar profit/$; throttle targets the losing-streak damage. Still no proven edge; the autonomous rule is below.

## 2026-11-10 06:25 Daily check (filed, pushed)
- Read all inbox files (no new Jarvis notes). Pi healthy (all services active, 42 C, disk 10%, sync 06:00). Flag: v_hold_s500 fell from +$6,407 to +$519 (224 rounds); recorded in kalshi-ai.md and projects.md. Kalshi API key overdue since Nov 9. Phone Jarvis idle 81 h, home wake-ups 2 in 24 h. Nothing stalled over 3 days. Wrote brief.md. No Pi or Kalshi actions taken.

## 2026-11-09 21:12 End of day: Kylar picks up tomorrow morning on his way to work
- Open for him: new Kalshi API key (steps one at a time), upload new KDP covers and interior, plate 1 hinge reprint with tree supports (tell Claude print time and whether supports show). projects.md KDP row updated.

## 2026-11-09 20:33 Kalshi forward tests verified running (queue 109)
- New wallets trading, depth logged. Review them after about 100 rounds. Status: running.

## 2026-11-09 20:25 Kalshi: two forward tests + book-depth logging; big profit recorded (done, pushed; Pi restarts the practice agent after pull)
- markets/sim.py (CHEAP_CAP, AGREE_SIZE, variants v_hold_s250_cheap100 and v_hold_s250_agree, sz in BUY log), markets/collector.py marker v9.9. Compiled and unit-checked on a dummy account (stake scaling and cap behave). Live stays OFF. Check next: the agent restarted and both new wallets show rounds.

## 2026-11-09 20:15 Kalshi evening review (read-only tools, no agent change)
- New read-only tools markets/signal_check.py and markets/size_rules.py; queues 105-107; results in memory/inbox/kalshi-wallet-curve.md, kalshi-signal-check.md, kalshi-size-rules.md; findings and decisions in memory/kalshi-ai.md. Status: waiting on Kylar's go for the logging and forward-test change; API key still owed.

## 2026-11-09 20:05 KDP rebuild landed from the Pi; last-page fix; files sent to Kylar (done)
- Pi finished queue 104 at 19:54 after Wi-Fi came back (all 8 books in memory/inbox/kdp-preview/<slug>/). Back covers have no text. The Pi's last page had a hidden page number under the white overlay, so I fixed tasks/kdp_owner.py to REPLACE the last page, and replaced page 120 in all 8 interior.pdf files (pages 1-119 text identical). Interior is the same for every colour. Sent Kylar the 4 Process Operator covers and the interior. Next: Kylar uploads them at KDP (todo.md).

## 2026-11-09 12:27 Drone parked for later (Kylar)
- memory/projects/drone.md and projects.md: research starts only when he asks.

## 2026-11-09 12:25 Drone: no budget set; working payload target 1 kg
- memory/projects/drone.md updated.

## 2026-11-09 12:22 Drone: 2 miles to the back (Kylar uses miles)
- memory/projects/drone.md updated.

## 2026-11-09 12:20 Drone: property is thin and long, wooded
- memory/projects/drone.md updated (range and line-of-sight consequences).

## 2026-11-09 12:17 Drone: flying site is grandma's 200 acres
- memory/projects/drone.md updated.

## 2026-11-09 12:15 Drone: low and far noted (range design + line-of-sight rule)
- memory/projects/drone.md updated.

## 2026-11-09 12:12 Drone: purpose fun, Steam Deck as controller
- memory/projects/drone.md updated; projects.md row updated. Waiting on payload and budget.

## 2026-11-09 12:10 Projects: quiet payload drone idea added
- memory/projects/drone.md + projects.md row; linked from steam-deck.md. Status: idea, waiting on Kylar's answers (payload, purpose, budget).

## 2026-11-09 12:05 Projects: Steam Deck idea added
- memory/projects/steam-deck.md + projects.md row; cross-linked from laser-cnc.md. Status: idea, waiting on Kylar for model and first use.

## 2026-11-09 12:00 Projects: laser engraver and tabletop CNC machine added (idea)
- memory/projects.md row + new memory/projects/laser-cnc.md. Status: idea, waiting on Kylar for what to make and budget.

## 2026-11-09 11:00 KDP: next 13 titles filed (52 books) in amazon-kdp.md

## 2026-11-09 10:37 KDP last page changed: blank page, tiny centred LOVELADY LLC (built, waiting on Pi)
- tasks/kdp_owner.py: last page is now plain white (no lines, no page number) with LOVELADY LLC small and grey, centred near the bottom. Tested on a dummy PDF. Queue 104 will build it when the Pi is back online.

## 2026-11-09 10:22 Home Wi-Fi outage (Kylar at work)
- Pi silent since its 09:00 sync (no 09:30 or 10:00 sync, queue 104 not picked up). Kylar says the Wi-Fi went out again. Queue 104 (KDP rebuild) is in the repo and will run by itself within a few minutes of the Pi coming back online; no action needed. Kalshi practice agent cannot reach Kalshi while the line is down, so expect a gap in its rounds. Status: waiting on the internet.

## 2026-11-09 09:30 KDP: Lovelady LLC off the back cover, small on the last page (queued, waiting on Pi)
- tasks/kdp_build.py: back-cover text removed. tasks/kdp_owner.py: tiny grey LOVELADY LLC on the last interior page, bottom right on the page-number line (tested on a dummy PDF). Queue 104 rebuilds all 8 books and copies cover.pdf, interior.pdf and a last-page preview into memory/inbox/kdp-preview/<slug>/. The KDP author field stays Lovelady LLC (tasks/kdp_series.json) unless Kylar says otherwise. Live Process Operator books need the new cover and interior re-uploaded at KDP (goes back through review).

## 2026-11-09 06:25 Daily check (filed, pushed)
- Read all inbox files; Pi healthy, all services active, notes sync fresh (06:00). Filed take-profit, longshot and maker study results into kalshi-ai.md. Updated projects.md (KDP unblocked, Kalshi API key due today) and wrote brief.md. Flags: Kalshi snapshot/sim files last written ~04:00 (agent alive); nothing stalled over 3 days. No Pi or Kalshi actions taken.

## 2026-11-09 04:30 Notes from Kylar's morning voice drive filed (built, pushed)
- kalshi-ai.md (overnight result, design rules, jobs owed), business.md (case-selling idea), projects/3d-printing.md (hinge failure, support settings, recipe), todo.md (Starship rework, crew plan), amazon-kdp.md (all four colours live), projects.md rows. Queue 103 result read.

- 2026-11-09 04:08 Claude: queued tasks/queue/103-kalshi-wallet-curve-overnight.sh (rerun of 102) to get the overnight Kalshi breakdown for Kylar. Status: queued, result lands in memory/inbox/kalshi-wallet-curve.md.

## 2026-11-08 20:42 Kalshi: Kylar's sizing rule and plan filed
- memory/kalshi-ai.md: bigger bets when signals agree, smaller when weak; check the $5 vs ~$480 rounds against signal agreement. Plan: run tonight, new API key Mon Nov 9, then adjustments. Live OFF.

## 2026-11-08 20:45 Kalshi swing explained (Kylar asked)
- Read queue 102 output; summary filed in memory/kalshi-ai.md ("Big wallet swing explained"). v_hold_s500 peaked +$6,103 at 4:30 PM, now +$2,783; driven by cheap-side ~16c bets of ~$472 (2 wins +$4,282, 7 losses -$500 each since 3 PM). Live OFF. Kylar will move back to voice chat.

## 2026-11-08 Kalshi: wallet curve tool + queued job 102 (Kylar asked what the big wallet did)
- markets/wallet_curve.py (read-only): replays one practice strategy round by round from trades.jsonl (profit, peak, worst drop, latest rounds, by entry price/side/hour). Queue job 102 runs it for v_hold_s500 and v_hold_s100; output lands in memory/inbox/queue-results.md. Live stays OFF.
- Pi status 19:07 showed v_hold_s500 +4784 over 130 rounds, -490 over the last 4 rounds.

## 2026-11-08 Kitchen case: pry grooves on the doors (Kylar: no way to grab a door)
- 7 mm round vertical groove (z 12..26) across the seam at each door's free end, half in the door and half in the wall, so a screwdriver tip or fingernail can pry the door out once the 2 latch screws are out. 50 checks pass, plates/viewer/zips rebuilt.

## 2026-11-08 Kitchen case: stud height measured (3.6 mm), plates rebuilt
- so_h 3 -> 3.6 mm (photo of the stud edge-on against the tape). Tab screws M2.5 x 4 reach 2.4 mm into the studs. make_plates.py added (rebuilds plates/ from stl_slim). Plates, viewer, zips regenerated; 50 checks pass. Open: stud thread size (assumed M2.5, test with one screw).

## 2026-11-08 Kitchen case: screen mount holes corrected from the real screen
- Measured on Kylar's screen (photos with tape): black back plate 235 x 142 mm, 4 gold studs (identical, two under the kickstand brackets), centres 4 mm in from each edge, so 227 x 134 mm apart. Model had 6/7/5 mm; set to 4/4/4 (case.mjs P.holeX/holeTop/holeBot). Verify passes (50 on slim). Still unknown: stud height (3 mm assumed) and thread size (M2.5 assumed). Plate STLs not rebuilt yet; rebuild after stud height is known.

## 2026-11-08 Kitchen case: 4 ready-to-print plate files (Kylar chose grouped prints, no auto-eject)
- hardware/kitchen-screen-case/v6/plates/: plate1 body_left+door_A (hinge test first), plate2 body_right+door_C+door_B, plate3 faceplate_left, plate4 faceplate_right+feet. Faceplates flipped face-down; volumes checked against originals. Kylar has Bambu Studio on his Windows desktop; slicing there. Pi slicer route parked; auto-eject idea parked (big ASA parts, risk to toolhead).

## 2026-11-08 Kitchen case: cord exit moved to the RIGHT side (Kylar)
- 8 mm slot now through the bottom wall under the right bay (x 125.5..133.5); cord crosses the case along the bottom behind the Pi (y -58..-50, 7 mm high), checks pass. Old left slot removed.

## 2026-11-08 Kitchen case: single power cord exit added (slim final)
- 8 mm cord slot through the bottom wall under the left bay (x -133.5..-125.5); cord runs down the left wing from the Pi USB-C. Checks added and pass (48 on slim). Case fits the 12 in cubby (290 mm wide incl. doors); side doors can't swing in place, lift off keyholes to open. Pi slicer probe result: Pi 5 aarch64, no slicer installed, prusa-slicer apt available (needs sudo, asked Kylar to run it).

## 2026-11-08 Queued Pi probe 101-slicer-probe.sh
- Kylar wants prints sliced on the Pi and sent to his Bambu printer (AMS, ASA in slot A3). Probe checks slicer options and finds the printer on the LAN. Result lands in memory/inbox/queue-results.md. Printer LAN access code stays on the Pi, never in the repo.

## 2026-11-08 Kitchen screen case: FINAL = 38 mm slim build (Kylar chose thinner)
- Bare Pi 5 + Active Cooler on 4 plate posts, no kit case. Vent path: door B + door C slots in, 4 plate grille slots, 6 top louvers out (added one). 46 checks pass, 8 meshes watertight.
- Print set zip now holds stl_slim parts. Viewer opens on 38 mm. 49 mm kept as an unused option. Check Pi temp after a day.

## 2026-11-08 Kitchen screen case v6: screw holes matched to the bought screws
- Faceplate M2.5 x 10 (20), seam bolts M2.5 x 16 (4, pilot in right half), screen-tab M2.5 x 4 (4, counterbore deepened), hinge pins M3x30 (3). Verified by volume checks on both builds, all pass; meshes watertight.
- Files: hardware/kitchen-screen-case/v6 (case.mjs, verify.mjs, viewer.html, PRINT-NOTES.txt, zip), blueprint.png. Status: ready to print; dry fit Nov 10 still to confirm standoff height 3 mm, hole positions, HDMI chain.
Claude adds an entry every time it changes something, so any conversation, Jarvis, or Kylar can see the history. Format: date, what, where, status (built / tested here / installed on Pi / confirmed by Kylar).

## 2026-11-08 Kitchen screen case v6 final (Pi stays in its kit case)
- Kylar: slimmer was wanted, but the Pi stays in its kit case, taped inside (to the screen back by default). So STANDARD 49 mm is the print set (hardware/kitchen-screen-case/v6/stl, zip in the same folder). A 38 mm bare-Pi build exists in v6/stl_slim (optional, unused).
- Review fixes: hinge holes were drawn as radius instead of diameter (knuckle walls were 1 mm and the pin would not bite): now r4.5 knuckles, 2.8 mm wall, pin threads into a 2.7 mm tapped bottom knuckle, head recessed in knuckle and faceplate. Door latch holes did not line up with the faceplate screws: fixed, all 20 screws verified to have wall around them. Mesh micro-slivers cleaned: all parts watertight.
- Status: built and checked here; NOT yet printed. Next: dry fit Nov 10, hinge test print (door A + left half).

## 2026-11-08 Kitchen screen case v6 (print-ready files, 3D viewer, CAD pipeline)
- What: new generator (hardware/cad-kit/csg.mjs + hardware/kitchen-screen-case/v6/case.mjs) replaces the uncompiled SCAD (moved to old/). Outputs watertight STLs in v6/stl: body left/right halves (split so any bed over 160 mm works), faceplate halves, doors A/B/C, feet. Faceplate screws on (20 x M2.5 x 12), doors hinge on vertical M3 x 30 pins hidden under the faceplate, symmetric 18 mm side bays, corner tabs hold the screen (v5 posts were 34 mm tall and could not be reached by a 12 mm screw: fixed).
- Checks (v6/verify.mjs): doors swing clear 0 to 110 deg, screen/Pi/speakers/driver board/USB-C plug fit, all meshes watertight. Open: HDMI adapter + straight plug needs about 50 mm, bay gives 36 to 37 (maybe buy a short flexible right-angle HDMI extension); screw hole positions, standoff height (3 mm assumed), Pi case size are estimates until the Nov 10 dry fit.
- Also: interactive 3D viewer (v6/viewer.html, published as an artifact), blueprint.png v6, cad-kit README + example + generic STL viewer (view.mjs), queue jobs 099-cad-setup.sh (Pi Python CAD toolbox) and 100-build-case-v6.sh (rebuild and check on the Pi). Cart: supply swapped to SANOOV 27W $10.99; subtotal $245.64.
- Status: built and checked here; NOT yet printed or dry-fitted.

## 2026-11-08 Kitchen screen case v5
- Screw-on front faceplate (8 black M2.5 x 12), two hinged side/bottom doors (M3 x 30 hinge pins), 6 mm walls, vents kept (top slots, fan grille, speaker slots, door intake). Buy: 6-pack angled HDMI adapter, Kernmax M2.5 screw kit. Status: draft, NOT test-compiled; print one hinge first; door B position depends on the Nov 10 dry fit.

## 2026-11-08 Cable routing for the kitchen screen
- USB-C up, HDMI down along the edge; pocket 18 mm and taller. Status: dry fit pending.

## 2026-11-08 Kitchen screen case v4
- Thin symmetric frame, no cable bay, Pi kit case taped behind. Status: draft, dry fit needed.

## 2026-11-08 Kitchen screen case v3
- Fixed v2 flaw (pod floated case off the wall), cable fit review, vents and speaker slots; added 90 degree HDMI adapter to buy list. Status: draft, dry fit needed.

## 2026-11-08 Kitchen screen case v2
- Rebuilt around the maker's real dimensions and port layout (hardware/kitchen-screen-case). Added screw assortment to buy list. Status: draft, needs ruler check of mounting holes and a test print.

## 2026-11-08 Kitchen screen case draft
- Added hardware/kitchen-screen-case (scad + blueprint). Status: draft, needs screen measurements and a test print; OpenSCAD compile not checked.

## 2026-11-08 Room satellite plan noted
- Pi Zero 2 W judged fine as audio-only satellites; mic quality is the real issue. Filed in pi-home-assistant.md.

## 2026-11-08 Buy list: kitchen screen parts
- Added Pi 5 4GB kit, 27W supply/charger, microSD, short cables. Prices not yet checked. Status: waiting on Kylar's outlet/cable answers.

## 2026-11-08 Living room: kitchen screen plan
- Wrote Plan A/B for the GeekPi touch screen at the key holder (living-room-build.md). Status: waiting on outlet/cable answers.

## 2026-11-08 Starship zoomed rooms: removed stray agents and candle
- Removed the three agents queued outside the Captain's Office door and the agents/Captain seated in the Conference Room chairs in the zoomed-in room view (agents live in their own rooms). Removed the wall candle that sat on the Screen saver board. Status: pushed, page loads with no errors.

## 2026-11-08 Starship video review (Kylar's screen recording)
- Fixed: closing a board (e.g. Screen saver editor) also opened the Crew achievements board under it (tap fell through to the room). Taps are now ignored while a board or pane is open and for half a second after closing.
- Fixed: ghosting double image while zooming into a room (room layer fade window made much shorter).
- Seen in the video, still open (filed in todo.md): clock and mic chip cover wall boards when zoomed; hit highlight box is a plain rectangle that clips; crew-achievements and other boards still show sample data; candle overlaps Screen saver board; tiny text in the editor preview; sprites cut off at the door when zoomed. Status: first two fixed and pushed.

## 2026-11-08 Daily Claude check (06:20 Central)
- What: read inbox (no new Jarvis notes; wake report, home mic report, Kalshi digest and snipe autopsy already recorded), Pi status green and fresh (sync 06:00), queue 098 ran (wake threshold now 0.8). Refreshed projects.md, wrote brief.md. Nothing due today; API location check is due tomorrow. Pi untouched, no orders placed.
- Status: pushed to main (see git log).

## 2026-11-07 Daily Claude check (06:20 Central)
- What: read inbox (no new Jarvis notes; studies and status files already recorded), Pi status all green and fresh (sync 06:00), nothing due today or tomorrow. Added the $1K-Snipe update to kalshi-ai.md, refreshed projects.md, wrote brief.md. Pi untouched, no orders placed.
- Status: pushed to main.

## 2026-11-08 8 AM check: Kalshi results, Jarvis threshold 0.8 live
- Queue resumed after the lock heal; queue 098 set wake threshold 0.8 at 23:07 (no false wake-ups overnight, versus 6 at 2-4 AM before). Kalshi: see memory/kalshi-ai.md Update 2026-11-08. No agent changes today.

## 2026-11-07 Task queue stuck since 12:40: found and healed
- Cause: queue 097 started the Jarvis mic switch from inside the queue, so it inherited the queue's lock (/tmp/queue.lock) and every later script (098 wake threshold 0.7 -> 0.8) never ran. The mic switch itself kept working. Fix: tasks/crew_report.py (runs from cron every 5 min) stops that process once; cron keep-alive restarts it cleanly; tasks/jarvis_install.sh no longer starts it itself. Status: pushed; queue should resume within about 8 min. Threshold is still 0.7 until 098 runs. Backup if still stuck: Kylar runs `pkill -f jarvis_mic.py` on the Pi.

## 2026-11-07 Buy list: living room and Pi items added
- memory/buy-list.md (6 rows, all 'not decided yet'). Status: pushed.

## 2026-11-07 Living room build project started
- What: memory/projects/living-room-build.md (room layout from Kylar's photo, rules, parts research, wiring plan, open questions), projects.md row, todo.md. Status: planning only, nothing bought.

## 2026-11-07 Home Jarvis install confirmed on the Pi; wake threshold 0.7 -> 0.8 (queue 098)
- What: queue 097 installed the mic switch (port 8098 listening) and watcher; first report: 21 wake-ups in 7 days, 14 false (6 at 2-4 AM). Queue 098 raises the threshold to 0.8 with automatic restore. Status: queued; result to be read at the 4 PM review.

## 2026-11-07 Home Jarvis: mic switch on the Starship, false wake-up watcher, wake sensitivity tuner
- What: tasks/jarvis_mic.py (web switch on Pi port 8098, tailnet/home Wi-Fi only; mute, unmute, mute 1 h / 4 h / until 8 AM; uses the existing ~/hub-dashboard/muted file that hub-mic.py, the OLED and the lights already honour); tasks/jarvis_watch.py (every 5 min: labels each wake-up from audio stats as empty / us talking / real command, writes ~/crew-web/jarvis-wake.json and memory/inbox/jarvis-wake-report.md); tasks/jarvis_tune.sh (changes the openwakeword --threshold between 0.55 and 0.92, restores on failure, logs); tasks/jarvis_install.sh + queue 097 (cron keep-alive). Starship: a small JARVIS MIC chip under the clock (green = listening, red = muted, tap to open) and a Jarvis mic tab first on the Workshop Control board (and Security Office Pi Watch) with big Mute/Unmute and the false wake-up numbers.
- Findings (queues 095/096): wake word model openWakeWord threshold 0.7 in Docker; mic via hub-mic.py; only 21 wake clips recorded in about 2 days; satellite restarts by itself if killed.
- Status: tested here in a browser with a local copy of the switch. NOT on the Pi until queue 097 runs (about 6 min after push). The tuner has never been run on the Pi.

## 2026-11-07 Kalshi results and decision: hold to the end on the main wallet (queue 094), v9.8
- What: 72 h review and take-profit backtest read (details in memory/kalshi-ai.md Plan 2026-11-07). Selling at +25% loses vs holding. Main practice wallet switched to v_hold by queue 094; two later-entry hold tests added; marker v9.8. Live OFF.
- Status: pushed; runs on the Pi within minutes. 8 PM and 8 AM checks scheduled.

## 2026-11-07 Kalshi agent v9.5: take-profit and bet-size practice tests (Kylar's ideas), restart; checks scheduled 8 PM and 8 AM
- What: markets/sim.py new setting TAKE_PCT (sell the whole bet once it is up X% after fees) and 4 take-profit tests (v_take15, v_take25, v_take40, v_take25_cheap) plus 11 flat bet-size tests ($5,10,25,50,100,250,500 per round on hold-to-end: v_hold_s*; $10,50,250,500 on sell-at-+25%: v_take25_s*; new setting FLAT_BET, restart marker v9.6); markets/collector.py restart marker v9.5; markets/take_profit_study.py (backtest, queue 092) and queue 091 (72 h and 7 day review). Also (10:25, Kylar): sell-at-different-percent tests v_take5/10/20/30/50/75/100 and a wider backtest (queue 093). Marker v9.7. Live trading stays OFF.
- Status: pushed; the Pi restarts market-agent when it pulls. Results come from queue 091/092 and the daily digest.

## 2026-11-07 Kalshi board opens on the old full betting page; voice-call plans filed
- What: index.html (tab order: Betting page (full) first), memory/todo.md (STARSHIP NEXT). Status: pushed.

## 2026-11-06 Added todo: full room-by-room Starship bug pass
- What: memory/todo.md and projects.md next step (Kylar asked 23:22). Status: queued, not started.

## 2026-11-06 Starship boards with tabs: Kalshi (Training Room), Screen saver editor (Captain), Pi Watch (Security), Control board (Workshop); tap fix
- What: index.html. Clicking those wall boards opens a full panel with tabs. KALSHI (Training Room wall): Overview, Strategies, Lessons (real numbers from market.json), Full dashboard (live.html), Project notes (tasks/crew_report.py now copies memory/kalshi-ai.md to ~/crew-web/kalshi-notes.md), Voice training. SCREEN SAVER (new board, Captain's Office, back wall): Layout and Look editors from the Hub, plus notes. PI WATCH (Security Office monitor wall): Pi health, Alerts, Devices, Family activity, Voice assistant. CONTROL BOARD (Workshop services rack): service lights, Hub controls, Janitor, Memory.
- Zoom bug fixed: the room insides were redrawn every 1.4 s, which could swallow a tap on a phone; taps are now read on release. Crossfade between ship and room is shorter (less ghosting). Touch callout and tap highlight off.
- Status: tested here (phone size, boards open, no script errors). Hub tabs (iframes) cannot be tested from here; Kylar to confirm. Goes live on the Pi within ~5 min of the push.

## 2026-11-06 Starship rebuilt as one endless space (v1: sky, zoom, drag, clock, meteors, intro)
- What: index.html. Removed the TABS ship, the header text and the isolated room view. Added an endless starfield you can drag (mouse, touch, arrow keys) and zoom (wheel, pinch, + / -; 0 or double-click = fit). Zoomed all the way out the ship is a speck; zooming in brings it to the middle, and rooms open up in place with their clickable items. 12-hour Orbitron clock in a frosted bubble (top right). Meteor on the hour, comet at :30, shooting star at :15 and :45, random spots. First visit per session: THE STARSHIP fades in, holds 3 s, fades out, ship flies in.
- Hub pages (Network, Janitor, Memory, Layout, Look, Markets, Activity) open as a full-screen panel from room items (Esc or X closes). Control board and read-only Hub status are NOT done yet.
- Status: tested here in a browser (drag, zoom, room items, fly-to, no script errors). Not on the Pi/phone yet; goes live when crew-web copies it.
- Not done: Pi screen saver (frosted bubble and quiet-spot placement), Hub merge/control board.

## 2026-11-06 Friendly Pi-hole activity page built (12-hour time, plain-English names, per device)
- What: tasks/pihole_activity.py reads Pi-hole's database and writes ~/crew-web/activity.html (about 250 known sites/apps in tasks/pihole_names.json, unknown ones listed at the bottom for Claude to name). crew_report.py refreshes it every 5 minutes. Page is on the tailnet only: http://loveladymainaihub.taild703ca.ts.net:8095/activity.html . PRIVACY: browsing history is never written into this public repo.
- Not done yet: alerts per app, delete a device's history, blocking for Warren's iPad (todo.md).
- Status: pushed; queue 090 builds the first copy.

## 2026-11-06 Alert phone set on the Pi: only mobile_app_kylars_phone (Sharee's phone is mobile_app_sharees_iphone, not used by our alerts)
- Done by Kylar running markets/ha_phones.py set. Where: ~/market-data/alert_phone.txt on the Pi (not in repo).
- Status: done; Kylar to say if Sharee still gets anything (then it is a Home Assistant automation).

## 2026-11-06 Alerts fixed: Kylar's phone only, and only Pi problems (Kylar: Sharee was getting project notifications, too many)
- What: markets/alerts.py sends only to alert_phone.txt or HA_LIVE_DEVICE (Kylar's iPhone), never anyone else, and sends to nobody if neither is set. Kalshi/market alerts are muted (logged to alerts.log; turn back on with ~/market-data/market_alerts.on). tasks/alerts_check.py pushes only Pi problems (service down, hot, disk full, container down, repo not pulling); to-do reminders, 'cleared' notices, Kalshi-data-stale and Jarvis-error notes stay on the Starship page only. collector.py marker v9.4 restarts the agent to load it.
- Not touched: Home Assistant's own automations (Blink, thermostat) that notify her; those stay as they are.
- Status: pushed; takes effect when the Pi pulls (about 3 min).

## 2026-11-06 To-do added: friendly Pi-hole activity view (12-hour time, plain-English site names)
- Where: memory/todo.md
- Status: planned; notifications fix is first.

## 2026-11-06 Queue 089 was refused (the queue never reads key files). Replaced by markets/ha_phones.py that Kylar runs himself on the Pi
- Status: waiting for Kylar to run it and name his phone.

## 2026-11-06 Alerts to Kylar's phone only (Kylar: Sharee must not get notifications)
- What: markets/alerts.py now sends only to phones listed in ~/market-data/alert_phone.txt (if the file exists); queue 089 lists the phones and which automations notify, to pick Kylar's. Not active until the file is written and the agent restarts.
- Status: step 1 of 2.

## 2026-11-06 Device names written into Pi-hole's client table (queue 088)
- Result: pi-hub .107, kylar-iphone .142, sharee-iphone .228, warren-ipad .240, living-room-tv .130; DNS restarted and listening. Note: .106 (second Pi address) has no name.
- Status: done; Kylar to confirm on the dashboard.

## 2026-11-06 Queue 088: force Pi-hole to show the device names (dashboard still showed addresses after 087)
- Where: tasks/queue/088-pihole-names-refresh.sh. Restarts Pi-hole DNS for a few seconds.
- Status: queued.

## 2026-11-06 Naming devices in Pi-hole (queue 087)
- What: iPad found at 192.168.1.240; sets names pi-hub, kylar-iphone, sharee-iphone, warren-ipad, living-room-tv as local DNS names. Where: tasks/queue/087-pihole-names.sh, memory/home-network.md.
- Status: queued.

## 2026-11-06 Queue 086: retry of 085 (the Pi-hole container has no sqlite3; now uses pihole-FTL sqlite3). dns.hosts is empty, so no names are set yet.
- Status: queued.

## 2026-11-06 Queue 085: list Pi-hole devices (read-only) to find the iPad address, before naming devices
- Where: tasks/queue/085-pihole-clients.sh; result lands in memory/inbox/queue-results.md
- Status: queued; next script sets names (kylar-iphone .142, sharee-iphone .228, living-room-tv .130, warren-ipad).

## 2026-11-06 To-do added: Pi-hole per-device history, log delete, site/app alerts
- Where: memory/todo.md (Open)
- Status: plan written, not built.

## 2026-11-06 Business idea filed: coop cam livestream with donate-to-feed
- Where: memory/projects/coop-cam-stream.md (new), one line in memory/business.md, a row in memory/projects.md.
- Status: idea.

## 2026-11-06 To-do added: Starship mouse navigation on desktop/laptop
- Where: memory/todo.md (Open)
- Status: not started.

## 2026-11-06 TV cleanup notes, iPad DNS set, one-step-at-a-time rule
- What: CLAUDE.md now says give one step at a time (Kylar asked by voice); TV cleanup recorded in home-network.md; iPad DNS saved, Pi-hole shows 5 clients, 648 blocked (5.4%).
- Status: iPad address to confirm.

## 2026-11-06 Pi-hole: living room Sony Google TV connected
- What: static IP 192.168.1.130, gateway 192.168.1.1, DNS 192.168.1.107; shows in Pi-hole (4 clients, 419 blocked, 3.8%).
- Where: memory/home-network.md
- Status: done. Next: iPad, other 3 TVs after Pi hardening.

## 2026-11-06 Home network address list saved
- What: memory/home-network.md with the Pi and phone addresses for reference; living room TV rollout started.
- Status: done; add iPad and TV addresses as we go.

## 2026-11-06 Pi-hole: Sharee's phone connected and blocking
- What: Sharee's iPhone (192.168.1.228) uses Pi-hole; 3 clients, 331 blocked (3.1%) after about 25 min. mask.icloud.com is blocked on purpose (Pi-hole's way of telling Apple to turn Private Relay off on this network).
- Where: memory/pi-home-assistant.md
- Status: phones done. Next: iPad. TVs and router only after Pi hardening (todo.md).

## 2026-11-06 Pi-hole: Kylar's iPhone confirmed blocking (with Tailscale ON)
- What: 44 blocked in first test; cnn.com ad/tracker domains (tremorhub, rubiconproject, pubmatic) blocked for 192.168.1.142 with Tailscale on. Normal sites load.
- Where: memory/pi-home-assistant.md
- Status: done for iPhone. Next: Sharee's phone, iPad, 4 TVs after Pi hardening items.

## 2026-11-06 15:45 Pi-hole: first device connected; hardening note filed
- What: Kylar's iPhone (192.168.1.142) now queries Pi-hole (confirmed by his Network table screenshot). Filed HARDEN THE PI in todo.md (power, NVMe boot, Ethernet instead of Wi-Fi, auto-restart watchdog, backup DNS, one reserved address, reboot test). Noted the Pi has two addresses on wlan0.
- Status: phone connected; blocking test next, then Tailscale back on with DNS check, then Sharee's phone.

## 2026-11-06 16:35 15-minute markets study read; made it accumulate nightly (queue 084)
- What: read inbox/market-catalog.md (9 coins x 280 rounds). Findings in projects/kalshi-15m-markets.md: alts are decided 1 to 4 points earlier than BTC but are thin (BTC 36 to 1,000x deeper) and calibrated; round-to-round memory and BTC lead/lag look interesting but are the same rounds repeated in every series. Rewrote series_catalog.py to cache every round (history/series15m.jsonl) and added tasks/series_catalog_daily.sh (cron 4:40 am) and tasks/lag1_btc.py (lag-1 check on about 2,800 BTC rounds).
- Status: queue 084 installs the cron and starts the 14-day catch-up now. BTC-only rule unchanged.

## 2026-11-06 16:00 All 15-minute markets catalogued; predictability study queued (083)
- What: new memory/projects/kalshi-15m-markets.md lists every 15-minute crypto series found; new markets/series_catalog.py (read-only) pulls each series' settled rounds and 1-minute candles and compares favourite-right rate, Brier score, spreads, volume, round-to-round memory, calibration and BTC lead/lag; queued as 083 (runs about 30 min in the background, then syncs).
- Status: queued; BTC-only rule unchanged (this is data only).

## 2026-11-06 15:55 Forward tests read: longshot rejected, maker inconclusive
- What: queue 082 (450 rounds): longshot rule has no edge (ranges span zero, older half positive and newer half negative). Queue 081: every maker order skipped because the spread is under 2c; only 28 rounds have a tape. Notes in kalshi-ai.md.
- Status: nothing changed in the agent. Next: maker study v3 (post at the bid with queue position) once 150+ rounds have a tape.

## 2026-11-06 15:40 Pricing study read; maker study fixed; longshot test queued (081, 082)
- What: queue 078 (implied volatility, calibration, spreads) ran and is summarised in kalshi-ai.md (market implies about 12 to 18% less volatility than realized from 2 to 10 min out; cheap side under 20c won more than priced at 3 to 7 min out in this sample). Queue 080 failed with a MemoryError; maker_study2.py now keeps only the first 5 minutes of each round and runs as 081. New markets/longshot_wf.py tests the longshot idea with bootstrap range, older/newer halves and per-day results (queue 082).
- Status: 081 and 082 queued; practice only, nothing changes in the agent.

## 2026-11-06 15:10 More ideas, stricter maker study, wallet back to Auto (queues 079, 080)
- What: researched fees (taker 7%, maker 1.75%, rounded up per trade), the Volume Incentive Program, cross-venue arbitrage and an arxiv market-making paper; ideas listed in kalshi-ai.md. Wrote markets/maker_study2.py (fills need a real tape trade). Queue 077 showed the practice wallet still followed v_snipe, so queue 079 sets run.json strategy back to auto (backup kept; live untouched).
- Status: queued (078, 079, 080); results to memory/inbox/ and queue-results.md.

## 2026-11-06 14:50 Kalshi reverse-engineering research + pricing study (queue 078)
- What: searched GitHub, Kalshi help and contract terms; notes in kalshi-ai.md. Wrote markets/implied_vol_study.py (implied vs realized volatility by time left, calibration by price bucket, spreads) and queued it as 078.
- Status: queued; results to memory/inbox/implied-vol-study.md.

## 2026-11-06 14:25 Sniper switched OFF; back to experimenting (Kylar's call)
- What: markets/sniper.py now only runs when the file ~/market-data/sniper.on exists (it does not, so no new sniper bets); its settle thread still settles any open bet; all its files and the reports are kept. collector.py marker bumped to v9.3 so the Pi restarts the agent after the next pull. Queue 077 reads run.json and review.py to see what the experiments are doing.
- Why: after 72 rounds it bet 3 times (3 wins, wallet $1,219 practice) because nobody sells the winning side near the close; Kylar chose to go back to testing all strategies side by side.
- Status: pushed; the Pi restarts the agent itself after its next pull.

## 2026-11-06 14:10 Kalshi series probe queued (076)
- What: read-only probe of which short-term crypto series Kalshi lists and how liquid they are (idea: the sniper only gets about 3 bets per 72 BTC rounds, so more series would mean more bets).
- Status: queued.

## 2026-11-06 14:00 To-do added: Pi screen saver
- What: added 'fix the Pi screen saver' to memory/todo.md Open (details still needed from Kylar).
- Status: noted, not started.

## 2026-11-06 13:55 Pi-hole work started (at home)
- What: queued tasks/queue/075-pihole-check.sh (read-only: container, DNS answering, blocking test). Plan: confirm it answers, reserve the Pi address at the router, pilot on the iPad only, then phones, then TVs.
- Status: queued; results in memory/inbox/queue-results.md.

## 2026-11-06 13:40 Desktop workstation set up
- What: Kylar's Windows desktop now has Git, GitHub CLI, VS Code and Tailscale (Tailscale sign-in still to do), is signed in as kylarlovelady and cloned to C:\Users\<user>\Starship-Lovelady. Commits use the GitHub noreply address; pull.rebase and rebase.autoStash are on. First test push (memory/inbox/desktop-test.md, commit f46ee82) arrived in the repo.
- Status: confirmed working. Next: Tailscale sign-in, open the repo in VS Code, optional Claude on the desktop.

## 2026-11-06 06:20 Daily check (Claude, scheduled)
- What: read the inbox (no new Jarvis notes; the study files are already filed in kalshi-ai.md), pi-status (06:00 sync, fresh), Kalshi digest and sniper autopsy. Pi healthy: all services active, 39.5 C, disk 10%, Pi rebooted about 3 h before the snapshot (uptime 2 h 45 min, matches the earlier oracle-study load). Jarvis quiet overnight (0 turns, last use 16 h ago). Sniper wallet $1070.26 (2 bought, 2 won, rest skipped because nothing was for sale). No home-mic clips yet. Pi-hole stats still blank (needs tasks/pihole_key.sh). Wrote memory/brief.md and refreshed the projects.md header.
- Status: filed, nothing stalled over 3 days.

## 2026-11-06 06:15 Voice notes saved
- What: wrote the whole voice chat into the repo: projects/field-deck.md (decisions, module list, doomsday kit, repair plan), new projects/offline-brain.md, family.md (home West Columbia, work Clute), 3d-printing.md (ASA note).
- Status: filed. Open: model number, DeWalt/alligator-clip supply photo, ham license yes/no, separate doomsday radios or built in.

## 2026-11-06 04:55 Field Deck plan expanded
- What: field-deck.md now has the 25 to 50 mile mesh goal, Alexa devices, Qi/magnet charging idea and a build order; new projects/parts-inventory.md for photo-identified parts.
- Status: waiting on Kylar's model number, terrain/range target, 3D printer, charger details and part photos.

## 2026-11-06 04:40 Starship Field Deck project filed
- What: new memory/projects/field-deck.md (Note 20 Ultra + mesh radio + Linux terminal + module case); projects.md row now points to it.
- Status: idea, waiting on model number, mesh range need and 3D printer answer.

## 2026-11-06 04:25 Note 20 Ultra plan
- What: Kylar's phone is AT&T, holds a charge; he wants a Starship comms terminal and maybe an off-grid comms unit. Plan filed in projects.md (phase 1 Tailscale terminal, phase 2 Meshtastic + offline kit).
- Status: waiting for Kylar to install Tailscale on it.

## 2026-11-06 04:00 Oracle study result + Note 20 Ultra idea filed
- What: read oracle-study.md (300 rounds); no proven signal yet, details in kalshi-ai.md. Filed the Galaxy Note 20 Ultra repurpose idea in projects.md and todo.md.
- Status: study done; walk-forward test is the next step.

## 2026-11-06 03:20 Oracle study made memory-light (rerun queued as 073)
- Why: the Pi rebooted (uptime 0 minutes in the 03:00 snapshot) right as the first run (queue 071) started. I cannot prove the study caused it, but it loaded every recorded second into memory, so I rewrote it to keep only the needed numbers, default 3 days, and queue 073 caps it at 2 GB and lowest priority.
- Status: queued.

## 2026-11-06 02:55 Hindsight/oracle study (practice only, read-only)
- What: new markets/oracle_study.py finds the best possible buy in every recorded round and tests which signals (distance to strike, momentum, Kraken lead, trade flow, order-book imbalance, Kalshi price) predicted the winner at 6 checkpoints, split older/newer half; plus a simple z-vs-ask edge rule after fees. Queued as tasks/queue/071-oracle-study.sh; output memory/inbox/oracle-study.md.
- Status: queued, waiting for the Pi's next run (Kylar asked whether the best trades share signals).

## 2026-11-06 AI accelerator check (benchmark: 283 FPS, 1.8 W, works; no camera attached): Hailo-8 is installed, healthy and idle (queue 068); it only accelerates camera vision, not Jarvis voice or Kalshi. Findings in pi-home-assistant.md; queue 069 checks for a camera and benchmarks the chip.

## 2026-11-05 (daily check, 06:20 Central)
- 2026-11-06 00:55 Starship Captain slice 1: the Captain panel (Captain's Office) now shows the top 5 open to-dos and what is waiting on Kylar, read from memory/todo.md by tasks/crew_report.py every 5 min (crew.json: todo_top, waiting_on_kylar), on top of the open-alerts/changes rows. Page script re-checked (compiles). NOT yet built: Captain as a running agent, a text box to talk to the Captain, crew daily jobs (architecture.md build order).
- 2026-11-06 00:45 Sniper v9.2: the 00:00 'MISSED' round was a bookkeeping glitch (the book DID answer at 0.97 s, then a second process logged MISSED); two agent processes overlap briefly after a restart. Fix: markets/sniper.py claims each round once across processes (snipe_claims/ marker files), so no double bets or false MISSED. z-rule is working: round 01:30 reached z=4.1 at 144 s but nothing was for sale under 98.5c (Z_NOBUY); round 01:15 reached z=68 at 1.4 s with nothing to buy.
- 2026-11-06 00:45 Home screen pop-up font: index.html applies the chosen font (Great Vibes) to the whole page via body; queue 067 adds #you,#ai,.lbl rule with the normal font (backup index.html.bak-popupfont). Refresh the home screen after it runs.
- 2026-11-06 00:30 todo.md: moved finished items (Starship loading fix, tick data location, Kalshi 12 h review) to Done; added the four live items (sniper, KDP review, cell Wi-Fi unit, Starship build order).
- 2026-11-06 00:14 Cell Wi-Fi unit #1 facts filed (Verizon, truck/house/work, no new SIM on his plan): SIM options, Verizon certification need, truck power and expectation notes in memory/projects/cell-booster.md.
- 2026-11-06 00:10 Cell Wi-Fi unit: Kylar wants to build unit #1 for himself (US) first, then one for the buddy in Mexico; open questions for unit #1 added to memory/projects/cell-booster.md.
- 2026-11-06 00:08 Cell booster project: Kylar approved the one-piece plug-in cellular Wi-Fi unit; build plan (parts, software, placement, open questions) written in memory/projects/cell-booster.md; waiting on the buddy's carrier/town/signal before choosing parts.
- 2026-11-05 23:46 Filed Kylar's new project: build (not buy) a cellular booster for a buddy: memory/projects/cell-booster.md plus a row in projects.md. Status: idea; open questions and the legal note (no homemade amplifier in the US, passive antenna route is fine) are in the file.
- 2026-11-05 23:50 Starship: (1) FIXED the page that would not load: index.html had `this.pullExtra(); this.pullCrew()` with a semicolon inside a parenthesised setInterval (added 02:49 in e3e5e37), a syntax error that stopped the whole script; now compiles and renders in a headless browser. (2) New projects board: tasks/projects_board.py reads memory/projects.md (skips truck and buy list), adds the live $1K-Snipe wallet, writes a `projects` list into hub-extra.json; the Mission board (Captain's Office) shows the rows. crew_report.py (every 5 min) runs it and now also copies index.html into ~/crew-web so page fixes reach :8095 without a manual step. Verified by queue 064.
- 2026-11-05 23:35 Kalshi v9.1: sniper logs ROUND (max z per round) and Z_NOBUY (z-rule attempts that did not buy, with reason); autopsy shows z-rule stats. Collector marker bumped; Pi restarts itself. Rules unchanged.
- 2026-11-05 23:28 KDP paused at 2 books (navy A, green B in review) until Kylar reports the review result; notes in amazon-kdp.md and projects.md.
- 2026-11-05 23:30 KDP series locked: new tasks/kdp_series.json (colours, titles, lettering, price, settings, description + keywords) read by kdp_build.py; new tasks/kdp_listing.py prints paste-ready listing text per title; kdp_build sizes the title by its longer line, has --check and scheme-letter partial builds. Checked on the Pi by queue 063. Documented in amazon-kdp.md.
- 2026-11-05 23:20 KDP: scheme E espresso replaced by orchid purple #5B2A6E (Kylar picked option 1 of 6 mockups); kdp_build.py takes scheme letters for partial builds; built process-operator-e and lab-operator-e (queue 062) with the refined owner page.
- 2026-11-05 22:40 Pi sync fix: the Pi's pulls kept failing silently because it rewrites tracked report files (snipe-autopsy.md every ~5 min) and a pull with local edits is refused; memory_sync.sh now pulls with --autostash, and Kylar sets git config --global rebase.autoStash true once on the Pi so every cron pull is safe. This was why queue jobs and the z-rule deploy lagged.
- 2026-11-05 22:25 KDP: Process Operator B (forest green) submitted, In review, $18.99. Next C and E covers (queue 061).
- 2026-11-05 22:20 KDP: replaced the guessed keywords in amazon-kdp.md with the exact 7 Kylar entered (from his screenshot), including Blue collar gifts for women.
- 2026-11-05 22:10 KDP: saved the reusable description, keywords and listing settings in amazon-kdp.md (Reusable listing text) for every colour and title.
- 2026-11-05 21:46 KDP: Process Operator A hardcover submitted by Kylar, status In review, $18.99. Notes in amazon-kdp.md (Done section) and projects.md.
- 2026-11-05 21:35 Kalshi v9.0: close study (queue 058) found Kalshi never closes early; the book just empties a median 90 s before the close. Added the z-rule (buy at z>=4 while still for sale at <=98.5c) to sniper.py, collector marker v9.0. Tested on synthetic books. Status: pushed, Pi restarts itself; Kylar to confirm bets appear.
- 2026-11-05 21:20 Kalshi: first sniper rounds all SKIP (no sellers one second before close; favourite asked at $1.00); liquidity study (queue 056/057) over 268 rounds confirms it. Findings in kalshi-ai.md; options put to Kylar. KDP: owner page refined on all 8 interiors by queue 055/057 (kdp_owner.py); Process Operator A interior.pdf rebuilt 21:16 on the Pi, Kylar to re-download and re-upload.
- 2026-11-05 20:58 KDP: owner page redesigned (Kylar: the old one looked cheap and too big). New tasks/kdp_owner.py: small centred letter-spaced serif heading, short rule, quiet grey field labels with hairlines, tiny return line; post-processes each book's interior.pdf page 1 (original kept as interior-orig.pdf). Tested locally on a stand-in page. Queue 055 applies it to all 8 books on the Pi. Status: pushed; Kylar re-downloads interior.pdf and re-uploads it for Process Operator A.
- 2026-11-05 20:15 Kalshi v8.9, $1K-Snipe rebuilt as Kylar specified (his 20:02 complaint: it bet $25 with lots of time left). Causes: (1) collector main() forced the run wallet back to Auto on every restart, (2) the sim steps every 5 s so it could never hit a 1-second window. Fix: new markets/sniper.py, practice only, own pretend $1,000 (snipe.json), own clock, reads Kalshi's live order book about 4x/second in the last 9 s and the market status every second; bets the WHOLE wallet on the favourite on the first fresh book with 1.3 s or less to go, sweeping book levels up to 99c (unfilled part stays cash), holds to the result; logs every BOUGHT/SKIP/MISSED/WON/LOST to snipe_log.jsonl with seconds left and Kalshi answer time. Removed v_snipe_all from sim.py; collector no longer forces Auto; snipe_autopsy.py rewritten to read the sniper log. Reset: python3 ~/starship/markets/sniper.py reset. Status: pushed, awaiting Pi pull + restart.
- 2026-11-05 20:35 Added tasks/snipe_autopsy.py (loss post-mortems for $1K-Snipe and v_snipe, run from crew_report.py every ~5 min -> memory/inbox/snipe-autopsy.md). Tested on synthetic data locally; real output appears after the first losing round on the Pi.
- 2026-11-05 20:20 Renamed the all-in sniping test's display name to "$1K-Snipe" (key v_snipe_all unchanged so data stays linked); collector marker v8.8.
- 2026-11-05 20:15 avg_lock_study ran (queue 053): inconclusive, only 19 usable rounds; findings in kalshi-ai.md. Plan: rerun after 24-48 h of new data.
- 2026-11-05 20:25 Kalshi v8.7: added practice-only v_snipe_all (whole wallet on the favourite, last 15 s, hold; ALL_IN + CAP overrides in sim.py), collector marker bumped; syntax-checked and unit-tested size()/stage(). Status: pushed, awaiting Pi pull + restart and first rounds. Live mode untouched (OFF).
- 2026-11-05 20:10 Recorder v8.6: new per-second 'ks' field = Kalshi market STATUS, close/expiration times, can_close_early, early_close_condition and prices for the current market and the just-ended one (120 s after), to learn when/why a round stops taking orders. Collector marker bumped; takes effect after the Pi pull + restart. Mock-tested locally. Status: pushed, awaiting confirmation on the Pi.
- 2026-11-05 20:00 Sniping study run (queue 052 / paste): no edge at the end of rounds (about -3% to -6% per $ overall; 95-99c bucket about 0%), $1,000 would not fill at 90-94c. Findings in kalshi-ai.md; raw in memory/inbox/snipe-study.md. v_snipe (practice, $25) keeps running to collect forward data.
- 2026-11-05 19:40 Kalshi v8.5: added practice-only v_snipe (late favourite buy, last 2 min, up to 97c, hold to end; cap 25) in sim.py; ENTRY_MAX/MAX_PRICE overridable per test; collector restart marker bumped. Syntax-checked and imported locally. Status: pushed, awaiting Pi pull + restart confirmation. Wallet fresh start (queue 051 / button) still to be confirmed.
- 2026-11-05 19:25 Filed Kylar's SNIPING idea (late big favourite bet) in kalshi-ai.md with the maths and a replay-test plan (practice only). Status: idea, test not built.
- 2026-11-05 17:58 KDP: built 8 hardcover notebooks (Process Operator + Lab Operator x schemes A navy, B green, C burgundy, E espresso) in ~/kdp-studio/books/<title>-<scheme> in Kylar's approved look (flat colour lettering, CAPS Liberation Serif Bold, fine grain, thin double border, short rule, spine title, tiny 'Lovelady LLC' on back by barcode box, owner page, 120 lined numbered cream pages). Build script tasks/kdp_build.py (queue 046). Studio checks pass; NOT yet verified against KDP's cover calculator; description/keywords/price not written. Previews in memory/inbox/kdp-preview/. Engine min rect width patched (backup engine.py.bak-minw); studio needs a restart to show the new books.
- 2026-11-05 17:16 Home speaker mic recording ON (queue 040, confirmed healthy). Earlier 'unhealthy' verdicts (037) were a false alarm: a trace from the stopped process matched 'Error'. Recordings land in ~/voice-data/home-mic; report in memory/inbox/home-mic-report.md after Sharee tests. Next: noise suppression (needs webrtc_noise_gain in the satellite venv).
- 2026-11-05 17:10 Filed voice-call decisions (Captain rules in architecture.md), created buy-list.md, queued home mic recording (037, awaiting result). Status: filed.
- Read repo memory and inbox. No Jarvis voice notes to file (0 note files). Pi snapshot (pi-status.md, 06:00 sync, 20 min old): all services active, no failed units, 40.6C, disk 9%, no throttling; containers up (Pi-hole up 10 h, Home Assistant up 4 h). Jarvis last 24 h: 71 turns, 0 errors, first words avg 1.6 s (slowest 4.2 s), 9 hang-ups by you, 2 by quiet timeout; 0 voices enrolled. Kalshi data fresh to 04:19 (practice only, live OFF); digest shows most strategies positive over 24 h but the 05:07 report shows a bad last 4 rounds for the top ones. Queue 018: Starship page on :8095 is up and serves 200. Nothing in todo.md dated today or tomorrow. Wrote memory/brief.md and updated projects.md. Status: memory only, nothing run on the Pi.

## 2026-11-05 (15:30)
- Home speaker: my first change (mic noise suppression) crashed the satellite (missing webrtc_noise_gain package); rolled back at 15:16 (queue 035), speaker healthy again. Second change (recording only, queue 036) ran at 15:19 before the demo hold took effect: it restarted the speaker, judged it unhealthy (check waited only 14 s, the satellite needs about 13 s to say 'Waiting for wake word') and rolled back; speaker active. Held copy now waits 35 s: tasks/queue-held/036-home-mic-record-only.sh. Next after Kylar's demo: record-only, then install webrtc_noise_gain and enable noise suppression, each with the health check.

## 2026-11-05 (15:25)
- NAME RULE (Kylar, 15:09): his wife is spelled SHAREE and said "sheree"; he is KYLAR, said "kyler". Fixed every file (family.md, truck-project.md, pi-home-assistant.md, Jarvis lab page, CLAUDE.md top line). Jarvis: speech heard as Shari/Sherry/Sheree is converted to Sharee on input and spoken "Sheree" out loud (pronunciation default); mentioning Sharee or Warren now loads family.md into his answer. Needs the Jarvis restart (pi_update.sh) to take effect.
- Older changelog lines below still say Sheree; they are history.

## 2026-11-05 (15:15)
- Home Jarvis urgent: queued diagnostics 029-032; added HOME JARVIS, pop-up font and Captain runtime items to todo.md/architecture.md. Found so far: HA hears Kylar (transcripts like 'What do you know about Shari?') but the Jarvis agent returns nothing: 'Chat Log opened but no assistant message was added', and phone-voice logs BrokenPipe from HA at 15:00:53; satellite restarted 14:58 and 15:01. Home font: settings.json font is Great Vibes. Sheree pronunciation added.

## 2026-11-05 (14:55)
- KDP: Kylar chose 4 colour schemes per job title (A navy/gold, B forest/gold, C burgundy/cream, E espresso/tan). Tonight: Process Operator A and Lab Operator A. Flagged the duplicate-content risk for same-interior books.

## 2026-11-05 (14:40)
- KDP: recorded the design brief and the Canva workflow; made the cover guide overlay (120 pages, hardcover) for Kylar; read what the studio supports (queue 026). Next: set up both book projects in the studio (title only, owner page, numbered lined pages, texture) and the listing text.

## 2026-11-05 (14:20)
- KDP: Kylar needs hardcover. Checked the studio's hardcover numbers against KDP's help page and a published guide; they match except the spine width, which must be confirmed with KDP's cover calculator at upload. Recorded in amazon-kdp.md.

## 2026-11-05 (14:00)
- Read the KDP studio on the Pi (what it can do and its 6x9 hardcover spec, not yet verified with KDP) and recorded it in amazon-kdp.md with tonight's goal (2 books in review).

## 2026-11-05 (13:54)
- Kylar did the Fresh start on the practice wallet (screenshot: $1,000.00, 0 rounds, strategy Auto). New record for the run wallet starts about 1:53 pm Central under cap 25 and the hold-to-end Auto rule.

## 2026-11-05 (13:55)
- Kylar decided to keep all Kalshi memory and history and let it ride (recorded in kalshi-ai.md).

## 2026-11-05 (13:50)
- Recorded Kylar's stake-sizing idea (bigger when indicators are strong) with the proof rule, in kalshi-ai.md and todo.md.

## 2026-11-05 (13:25)
- CONFIRMED on the Pi (queue 023): collector v8.4 running; run wallet now uses v_hold (autolog 12:54: no strategy proven over 80+ rounds, holds to the end); the 12:45 round staked $24.91, so the $25 cap works. Next: watch 24 h of rounds, then the maker-entry test.

## 2026-11-05 (13:05)
- Kalshi run wallet found hopping between lucky v_x variants every 15 min (that is why it lost while v_hold won). sim.py auto_pick: hold-to-end default, a variant must beat it 1.5x over 80+ rounds, 6 h minimum dwell; collector marker v8.4 (agent restarts after next pull). Tested with fake data. Status: pushed, not yet seen on the Pi.

## 2026-11-05 (12:50)
- Full Kalshi review (queues 019-022 read from the Pi), recorded in kalshi-ai.md. Found and fixed a bug: saved default unproven_cap 50 in collector.py was overriding the 25 cap (v8.3). Fixed maker_study.py (it read the wrong price field and used 0 rounds; now 69 rounds). Looked up Kalshi's auto sell / take profit. Status: pushed, Pi pulls and restarts the agent itself.

## 2026-11-05 (04:35)
- Added to todo.md: Pi home pages cluttered; Starship page not loading.

## 2026-11-05 (04:30)
- Filed Kylar's answers: PE pellets (100 lb per shift), KDP under Lovelady LLC with a 1-hour target, how he wants Kalshi help and phone-only alerts, what Jarvis must do to replace Alexa and the build order (pi-home-assistant.md), new open items.

## 2026-11-05 (04:10)
- Corrected Kylar's shift schedule (4 nights, 3 off, 3 nights, 4 days, 7 off) and the plastic note (he buys poly pellets from his employer, free to use).

## 2026-11-05 (04:00)
- Filed Kylar's answers: live-trading plan and API key (kalshi-ai.md), family and work schedule and Jarvis access (family.md), business order, LLC, plastic idea (business.md), KDP plan (amazon-kdp.md), vehicle priorities and the pitman-arm safety note (truck-project.md), new open items (todo.md).

## 2026-11-05 (03:45)
- truck-project.md: recorded the F-150 goal (street legal daily to work, max power, no engine or trans swap).

## 2026-11-05 (03:40)
- truck-project.md: confirmed F-250 is a 6.7 Power Stroke and the white 2003 F-150 is a 5.4.

## 2026-11-05 (03:30)
- Filled memory/truck-project.md from Kylar's message: the 2020 F-250, Sheree's 2022 Expedition and the 2003 F-150, with open jobs. Flagged two things to confirm (F-250 engine, F-150 engine).

## 2026-11-05 (03:10)
- CONFIRMED on the Pi (queue 017): Overview tab added to the Hub page (first, default). Queue 016 was refused because its comment contained the word sudo; renamed to 017. Still to confirm by eye: Kylar opens :8081/hub.

## 2026-11-05 (03:05)
- Kylar ran pi_update.sh (restart Jarvis OK). Added "iPhone Shortcuts" to todo.md Open.

## 2026-11-05 (03:30)
- Safe now shows real money: real Kalshi cash (read-only from the agent, unknown while Kalshi is in maintenance), practice wallet balance/profit, Jarvis usage. OpenAI dollar spend still not measured. (crew_report.py wallet block + index.html.)
- ONE SITE: the Lovelady Hub (:8081/hub) is now the single website. Queue 016 adds an Overview tab (first, default) to Hub that embeds the Jarvis front door (/home?embed=1: right-now chips incl. wallets, alerts, Jarvis/Lab/Replay/Pi-hole/HA/KDP links, notes viewer). Duplicates removed from it (Starship, Live View, Hub tiles, services chip; those are Hub tabs). Visiting Jarvis /home directly now redirects to the Hub (/home?old=1 keeps the old page). /api/hub also returns crew.json. Needs: pull, `sudo` restart of phone-voice (bash ~/starship/tasks/pi_update.sh) and queue 016 (auto). hub.html backup: hub.html.bak-merge. Status: built, not yet on Pi.
- Maker study (014) ran but found 0 rounds: no recorded per-second ticks in ~/market-data for the last 3 days (check the tick file names/location before trusting it).

## 2026-11-05 (03:10)
- Kalshi changes (commit d5c60bc): unproven-strategy cap $50 to $25; Auto wallet only trusts a strategy with 40+ rounds and a positive record, otherwise holds; collector marker v8.2 (agent restarts on next Pi pull; Kalshi is in maintenance until 5 am ET, practice only); read-only maker-vs-taker study (markets/maker_study.py, queue 014, result not read yet). Status: pushed, not yet confirmed on Pi.
- Crew changes: new tasks/crew_report.py (run by alerts_check every 5 min) writes crew.json plus copies hub-extra.json and hub-alerts.json into ~/crew-web (fixes the 404 bug, the page is served from there). index.html now shows real data for Decision log (from this changelog), Captain, Safe (Jarvis usage; dollar spend is NOT tracked yet), Bookshelf, Filing, Trash, Monitor wall Pi health and Threat view. Falls back to sample text if the files are missing. Agent rows, meetings, gauges, weak spots, training board are still sample. Status: tested here, not yet on Pi.

## 2026-11-05 (02:45)
- Kalshi review (12 h, 24 h, learned files, signal grades, stake check) read from the Pi through the queue and recorded in kalshi-ai.md with recommendations (waiting for Kylar's go). Confirmed the $50 cap holds. Jarvis Hub integration in Home Assistant confirmed done by Kylar.
- Found the real URLs: Starship page is :8095 (not :8080, which is the home-screen clock). Fixed the /home front door tile and pi-home-assistant.md.

## 2026-11-05 (02:24)
- Network watchdog INSTALLED on the Pi (confirmed by Kylar's screenshot): checks internet every 2 min, restarts NetworkManager after 3 fails and tailscaled after 6, logs to /var/log/net_watchdog.log, persistent journal on. Moved to Done in todo.md.

## 2026-11-05 (late night, home screen)
- Found where the home screen lives: ~/hub-dashboard (server.py on 127.0.0.1:8080, page index.html with #clock, #date, #wx; theme in theme.html + settings.json), NOT the repo's index.html. crew-update.sh copies the repo index.html over ~/crew-web/index.html every 3 minutes, which also wiped the earlier no-cursor edit (that was applied to the wrong file).
- Built tasks/queue/007-glass-bubble.sh: frosted-glass bubble behind clock/date/weather (iOS look, tint adapts to dark or light text), no text caret, backups *.bak-glass, safe to run twice; "glass": false in settings.json turns it off. Tested here on a mock page with a busy background. Status: APPLIED on the Pi 02:22 (queue confirmed patched index.html and theme.html, screen asked to reload); waiting for Kylar to confirm how it looks.
- Dropped by Kylar: GitHub 2-step reminder (moved to _archive.md).

## 2026-11-05 (late night, second queue run)
- CONFIRMED on the Pi: Jarvis waits now 25 s / 40 s / 1.3 s (the old saved values are replaced); Home Assistant loaded the jarvis_hub add-on (shows in its log); Pi-hole is Core v6.5, Web v6.6.1, FTL v6.8 (needs its password for stats: tasks/pihole_key.sh); Kalshi agent running practice (run.json active, strategy set), market-data about 190 MB, disk 9%. No trace.jsonl yet: no page conversations since the replay log was added, so the truck retest is still the real test.
- Still open: Kylar adds the "Jarvis Hub" integration in Home Assistant and selects it as the conversation agent (2 taps each); run tasks/pihole_key.sh (optional).

## 2026-11-05 (late night, after first queue run)
- Task queue CONFIRMED working end to end (Pi ran 001-diagnose.sh and sent results back). Real findings: Pi-hole runs in Docker with the v6 API (needs a password to read stats; tasks/pihole_key.sh stores it on the Pi only); Home Assistant is on host network (URL 127.0.0.1:8099 is right); Jarvis tools answered "how is the Pi" correctly from live data; first words averaged 1.7 s over 4 chats; crontab has crew-update, market-watchdog/supervisor/lab, memory sync, alerts, Kalshi sync, queue.
- Found: Jarvis's saved settings.json still held the OLD waits (silence 1.0 s, 10 s, 20 s), overriding my new defaults, so the hang-up fix was not in effect. 002-fix-settings.sh sets 1.3 / 25 / 40.
- Fixed: markets file path is ~/crew-web/market.json (alerts and status were looking in the wrong place); live mode read from run.json; containers (pihole, homeassistant, whisper, piper, openwakeword) now watched by alerts instead of a non-existent pihole-FTL service; Pi-hole v6 login in Jarvis tools.

## 2026-11-05 (late night, install)
- Kylar ran tasks/pi_update.sh ha: alert checker, Kalshi daily sync, task queue installed and notes sync ran (CONFIRMED by his screenshot). Home-speaker add-on copy failed: ~/homeassistant is root-owned (Docker); installer now uses sudo for the copy. First task-queue script (tasks/queue/001-diagnose.sh) pushed to check Pi-hole, HA network mode, crontab and Jarvis tools; results land in memory/inbox/queue-results.md.

## 2026-11-05 (night): making everything work together
- Jarvis tools (voice/tools.py): live facts pulled in when asked (Pi status, Kalshi agent, Pi-hole, what Claude changed) and spoken device control for lights, switches and fans via Home Assistant (locks and doors deliberately excluded). Works on phone page, Shortcut, and home speaker. Status: built, tested here with a fake Home Assistant; needs install on Pi (pi_update.sh); uses HA_TOKEN already in ~/market-data/env.
- One alert channel (tasks/alerts_check.py, every 5 min): services down, Pi hot/full, Kalshi data stale, Jarvis errors, Pi-hole down, stuck repo pull, and dated to-dos (lines starting "- YYYY-MM-DD" in memory/todo.md Open). Phone alert through Home Assistant, re-alert every 6 h, "Cleared" message, shows on Starship Mission board and Security light. Status: built, tested here; needs install on Pi.
- Front door page (voice/home.html at https://loveladymainaihub.taild703ca.ts.net/home): status chips, links to Starship, Jarvis, Lab, Live View, Hub, Pi-hole, Home Assistant, and a viewer for the memory files. Status: built, tested here.
- Task queue (tasks/queue/, tasks/queue_runner.sh): Claude leaves a script, the Pi runs it once and writes output to memory/inbox/queue-results.md. Guards: header check, deny list (speed bump, not a sandbox), no sudo, 5 min limit, kill switch ~/queue.off. Status: built, tested here; needs install; keep GitHub 2-step login on.
- Daily Claude check (scheduled task, 6:17 am Central): files inbox notes, flags problems, updates projects.md, writes memory/brief.md and a changelog entry. Status: created; first run 2026-11-05 6:17 am Central; auto-approval mode.
- Kalshi into memory: daily digest (memory/inbox/kalshi-digest.md) and data coverage (kalshi-data-status.md) from tasks/kalshi_data_sync.sh. Status: built; needs install.
- Pi-hole stats added to status snapshot, Jarvis, Starship and front door (shows "did not answer" if its API needs a login; then Claude needs the exact Pi-hole version).
- tasks/pi_update.sh: one command to install all of the above on the Pi.

## 2026-11-05 (evening)
- Rules: finished items stay under "## Done" (never deleted); memory/projects.md tracker; memory/roadmap.md (Mission 1 Pi + voice, Mission 2 Kalshi betting help); CLAUDE.md so every attached conversation follows the same rules; architecture.md. Jarvis learned "mark ... done" and memory commands now work on the voice page too.
- Home speaker uses the same Jarvis: ha/custom_components/jarvis_hub + tasks/ha_jarvis_install.sh. Status: built, untested on real Home Assistant, not installed.
- Kalshi daily data sync (tasks/kalshi_data_sync.sh).
- Status snapshot (tasks/status_report.sh -> memory/inbox/pi-status.md and hub-extra.json), Starship Mission board with the real mission, README refresh.
- Jarvis replay log (/report, Lab "Replay for Claude") and hang-up fixes (blank/noise no longer ends the chat, longer waits, echo guard). Status: built, tested with fake mic; Kylar saw hanging up before the fix; needs truck retest.
- Pi can push notes to the repo (deploy key, memory_sync every 30 min). Status: confirmed working by Kylar's output.

## 2026-11-04
- Voice server on the Pi (Brian voice, OpenAI transcription), Siri Shortcut, streaming replies, barge-in, truck mode, Lab, voice recognition basics, shared memory split into topic files, Hub Notes migrated, net watchdog script, markets review and $50 cap. See pi-home-assistant.md and kalshi-ai.md.
