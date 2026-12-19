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
- 2026-12-19 (run 3): queue 211 result had a bug on the ladder part (the /ladder URL gave no JSON; the leaderboard part worked). Wrote tasks/queue/214-ledger-judge2.sh (bash -n ok, read-only): reads ladder.json directly, prints v_prev100, v_prev45_100, v_mom3_100 and lad_* rows from the full leaderboard, recorder size. Result lands in queue-results.md; I judge it next run. Leaderboard at 05:19 (old data): v_mom3_100 +1125 over 103 rounds is still the only big winner; v_x wallets with 1700+ rounds are all negative after fees (-1.7% to -3.7% return). book1s.jsonl was only 13 lines (about 325 KB), so exact-book rerun of the ladder backtest is not possible yet (needs 2+ days).
- 2026-12-19 (run 2): built crowd wallets v_prev100 and v_prev45_100 in markets/sim.py (CANDLE modes 3 and 4: bet the side that won the last round, minute 1 to 8, $100 hold; 45c cap for the second). py_compile ok, headless signal check ok. Judge after 100+ rounds. Ladder judging still waits on queue 211 (not run yet at 05:16).
- 2026-12-19 (run 1): queued tasks/queue/211-ledger-judge.sh (live ladder wallet results since the 04:52 window change, practice leaderboard top 25, book1s.jsonl size). Result lands in memory/inbox/queue-results.md; I judge it next run.
### Looked into
- 2026-12-19: ladder backtest on 768 rounds lost for all 5 variants (-27% to -39% ROI), live ladder showed 0 rounds at the 02:10 check (before restart). pi-status 04:07 scoreboard: v_mom3_100 +1125 over 325 rounds with 22% wins; that is a few big winners, so noise until it repeats on unseen rounds.
### Proposed
- Next run order: judge 214, then read docs.kalshi.com/changelog and the three repo leads, then build v_mom15 and v_consensus wallets.
### Waiting on Kylar
### Voted down / dropped (with reason)

## Memory shelf (facts this agent keeps, one per line, dated)
- 2026-12-19: collector /ladder is on port 8097 (localhost on the Pi). v_prev100 and v_prev45_100 built 12-19. Still to build: v_mom15, v_consensus, timing 2-5, late certainty, lag, market making. Judge queue 211 first.

## After the trial
Run once a week unless Kylar says otherwise.
