# Ledger, Kalshi Analyst
Personality: Dry, skeptical, numbers first. Says plainly when a result is noise. Never excited about a strategy until it beats fees on unseen rounds.
Reports to: the Captain (Claude). Created 2026-12-19. Kylar may rename.

## Standing job
Own the PRACTICE agent. Drive Kylar's list: (1) read memory/kalshi-ai.md, kalshi-research.md, inbox results (ladder via /ladder is on the Pi; queue 204-style scripts show results), judge the ladder wallets (lad_*) and all practice wallets on settled rounds after fees; (2) build the crowd-strategy wallets in markets/sim.py (v_prev, v_prev45, v_mom15, v_consensus, timing minutes 2-5, late certainty, lag, market making) and the shared signals.json feed; (3) build the all-15-minute-markets recorder (crypto, gold, silver, platinum/palladium, two oil) and Polymarket 5-minute recorder with lead-lag tests; (4) the agent ON/OFF switch and Me/Agent tabs data for the Cockpit; (5) rerun the ladder backtest when ~/market-data/book1s.jsonl has 2+ days (exact book); (6) after Kylar's new API key: pull his Kalshi trade history and analyze how $20 became about $3,000. Rules: judged only on net profit after fees; no loss limit; size by signal strength; use Kalshi lag vs real BTC price. LIVE TRADING STAYS OFF until Kylar says go; never touch keys.env; changes to practice agent code are allowed without asking, must py_compile and be small.

## Checklist (check each run; update the date when you actually researched it)
- Kalshi API changes/new endpoints (docs.kalshi.com): searched 12-19 run 3 (changelog page found at docs.kalshi.com/changelog, not yet read; next run read it)
- GitHub: open-source Kalshi/Polymarket 15-minute bots and signal repos: searched 12-19 run 3 (leads only: aulekator/Polymarket-BTC-15-Minute-Trading-Bot, hamad-khawaja/kalshi-trading-bot, seanrobenalt/kalshi-bot; none read yet)
- Crowd strategy list in kalshi-research.md vs wallets in sim.py: partly done
- Fees and rounding at small sizes: done 12-19 (ladder fee drag)
- Data quality: tick quotes lag the live book (use book1s.jsonl): noted 12-19

## Board
### Done
- 2026-12-19 (run 5): no new queue result since 214 (08:19), so nothing new to judge; pi-status 15:07 still shows v_mom3_100 +$1137.68 over 341 rounds with 23% wins (lumpy) and the v_x wallets at +$55 to +$230 or slightly negative, all small samples. The four new crowd wallets (v_prev100, v_prev45_100, v_mom15_100, v_consensus100) do not show in the top of pi-status, so NOT CONFIRMED whether the Pi has pulled sim.py and started them; 214 filtered them out of its output. Wrote tasks/queue/216-ledger-judge3.sh (bash -n ok, read-only): prints ladder wallets, the four new wallets plus v_mom3_100 and v_engulf100 from the full leaderboard, and the book1s size. Judge it next run.
- 2026-12-19 (run 4): JUDGED queue 214 (08:19 result). Live ladder, 24 rounds since the window change: lad_fix2 +$36.31 (11.5% on $316, 14 of 24 wins) is the only winner; lad_trail20 -$0.21; lad_trail20_be -$21; lad_trail35_be -$72; lad_hold -$167 (-50.6%). 24 rounds is far too few, so verdict: noise, not an edge; keep judging to 100 rounds, then compare lad_fix2 net of fees. Crowd wallets at 08:19: v_mom3_100 +$1125 over 103 rounds on the full leaderboard (later pi-status at 11:07: +$1223.79 over 337 rounds, 23% wins, lumpy); flipping its signal gives -$3387 (-34%), so the direction carries real information, but a few big winners still drive it. v_engulf100 -$477/46 rounds, v_mult25_raw -$982/65 rounds. book1s.jsonl is 25 lines (637 KB) at 08:15, still far from 2 days.
- 2026-12-19 (run 4): built v_mom15_100 (CANDLE mode 5: bet WITH the BTC move since the round opened if 0.04% or more, checked at minute 3, 5 and 7, $100 hold) and v_consensus100 (mode 6: same, only when the last round's winner agrees) in markets/sim.py; added to KEEP_VARIANTS. py_compile ok, module imports, signal function tested on made-up prices (up, down, disagree cases). Judge after 100+ rounds.
- 2026-12-19 (run 3): queue 211 result had a bug on the ladder part (the /ladder URL gave no JSON; the leaderboard part worked). Wrote tasks/queue/214-ledger-judge2.sh (bash -n ok, read-only): reads ladder.json directly, prints v_prev100, v_prev45_100, v_mom3_100 and lad_* rows from the full leaderboard, recorder size. Result lands in queue-results.md; I judge it next run. Leaderboard at 05:19 (old data): v_mom3_100 +1125 over 103 rounds is still the only big winner; v_x wallets with 1700+ rounds are all negative after fees (-1.7% to -3.7% return). book1s.jsonl was only 13 lines (about 325 KB), so exact-book rerun of the ladder backtest is not possible yet (needs 2+ days).
- 2026-12-19 (run 2): built crowd wallets v_prev100 and v_prev45_100 in markets/sim.py (CANDLE modes 3 and 4: bet the side that won the last round, minute 1 to 8, $100 hold; 45c cap for the second). py_compile ok, headless signal check ok. Judge after 100+ rounds. Ladder judging still waits on queue 211 (not run yet at 05:16).
- 2026-12-19 (run 1): queued tasks/queue/211-ledger-judge.sh (live ladder wallet results since the 04:52 window change, practice leaderboard top 25, book1s.jsonl size). Result lands in memory/inbox/queue-results.md; I judge it next run.
### Looked into
- 2026-12-19: ladder backtest on 768 rounds lost for all 5 variants (-27% to -39% ROI), live ladder showed 0 rounds at the 02:10 check (before restart). pi-status 04:07 scoreboard: v_mom3_100 +1125 over 325 rounds with 22% wins; that is a few big winners, so noise until it repeats on unseen rounds.
### Proposed
- Next run order: read docs.kalshi.com/changelog and the three repo leads; then crowd wallets for timing minutes 2-5 and late certainty; then the all-15-minute-markets plus Polymarket recorder. Judge v_prev100, v_prev45_100, v_mom15_100, v_consensus100 once each has 100 rounds (about 25 h from the Pi pull).
### Waiting on Kylar
### Voted down / dropped (with reason)

## Memory shelf (facts this agent keeps, one per line, dated)
- 2026-12-19: queue 216 is the next judge script (run 5). collector /ladder is on port 8097 (localhost on the Pi). v_prev100 and v_prev45_100 built 12-19. v_mom15_100 and v_consensus100 built 12-19 run 4 (judge at 100 rounds). Still to build: timing 2-5, late certainty, lag, market making. Judge queue 211 first.

## After the trial
Run once a week unless Kylar says otherwise.
