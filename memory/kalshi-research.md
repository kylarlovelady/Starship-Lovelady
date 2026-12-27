# Kalshi research notes: what others do, what aggr.trade shows, what we test (2026-12-12)

Kylar (2026-12-12): "go all in on learning everything": aggr-style data, other creators' strategies, trend and candle templates, times, dates, entries, exits, amounts, news.

## What aggr.trade shows (and what we can get on the Pi)
aggr merges every exchange's trade stream into one tape: dollars bought vs sold by market takers (CVD, per exchange and total), spot vs perpetual delta, liquidations, open interest, funding, large trades. Source: github Tucsky/aggr, coinglass AGG CVD.
- Binance and Bybit (aggr's biggest feeds) block US addresses: probe 2026-12-12 gave 451 and 403. Not reachable from the Pi.
- Reachable and now recorded every 2-3 s (recorder.py, field `tape` per exchange as [taker buy $, taker sell $, trades]): perps OKX USDT, Deribit, Kraken Futures; spot Bitstamp, Bitfinex, Binance.US, OKX spot, Coinbase (field `flow`, older). Also OKX liquidations (coin and USDT margined, `liq`, `liq2`), OKX USDT OI and Hyperliquid OI and funding (`oi2`), OKX long/short ratio (`lsr`), OKX funding.
- Study: markets/tape_study.py (signals tested in both directions, first vs second half, shuffle check).

## What other people say and found (sources in the chat; summary)
- botforkalshi.com tested 6,298 settled KXBTC15M windows (Jun-Aug 2026): buying the leading side at the ask, held, lost after fees at every entry time (about -0.4 to -0.9 cents per contract); the leader wins only 0.3 to 1.8 points more than its price says. Buying 90-99c "sure things" near the close: win rate equals price, single losses wipe out many wins. Resting limit orders lose (adverse selection). Fading the leader loses about 1.6c before fees. Skipping volatile windows, changing entry time: no reliable edge. An LLM deciding trades: lost. Their conclusion matches ours: it behaves like a coin flip with fees.
- Open-source bots (Simple Kalshi Bot): PREVIOUS (bet same side as the last round), MOMENTUM (60 s spot move), CONSENSUS (both agree), MOMENTUM_15 (15-minute move), cheap-entry variant (wait for 45c or less). Polymarket 15-minute guides: "momentum lag arbitrage" (spot moves first, the contract price lags), enter minute 2-5, avoid the last 2-3 minutes.
- arXiv 2607.09426 (quarter-hour effect): trading bursts at :00/:15/:30/:45 (about 26% more trades in the first 10 s). Order imbalance predicts 4-12 hour returns, not a profitable 15-minute trade (gross edge about 0.5 bp vs 5 bp fee).
- arXiv 2602.00776: order-flow imbalance and spread predict very short-horizon returns across coins (seconds to minutes), mostly useful for market makers, not for taker bets with fees.
- arXiv 2608.21888: short-horizon mean reversion measured across 183 coin pairs; funding and trailing volatility flat.
Honest read: published evidence says no easy edge. Still worth testing on OUR data because our rounds, fees and prices are exact.

## Ideas to test (each as a practice wallet or a study, judged forward on unseen rounds)
1. Tape signals (merged CVD, perp vs spot divergence, liquidation bursts, OI change) vs the Kalshi price. (tape_study.py)
2. Candle templates on 1-minute spot candles: momentum 3 and 10 candles, RSI, Bollinger stretch (fade), engulfing candle. (tape_study.py)
3. PREVIOUS (same as last round) and its opposite; CONSENSUS of previous + momentum.
4. Momentum lag: Kalshi price vs spot move in the first minutes (lag.py exists: lag1_btc.py).
5. Quarter-hour start burst: direction of the first 10-30 s of each round.
6. Time of day / weekday / weekend (time_slots.py, session-gated wallets running).
7. News and big-event windows (CPI, FOMC, ETF news) on or off.
8. Entry minute and exit rules (innovator ladder keeps trying; board of 12).
9. Bet size (smaller stakes behave better; size does not change the edge, only the dollars).

## 2026-12-13 other Kalshi 15-minute markets
Series: KXGOLD15M, KXSILVER15M, KXWTI15M, KXBRENT15M, KXCOPPER15M, KXNATGAS15M, KXPLATINUM15M, KXPALLADIUM15M, 20 currency pairs (KXEURUSD15M ...), Treasury yields (KX2YRRATE15M ...), KXINX15M, KXNDQ15M. Gold median $535k per round, Brent $14k, copper $19k, FX $2-8k, yields $1-2k. Backtest: markets/multi_backtest.py.

## 2026-12-13 multi-market backtest, partial (gold, WTI, Brent, silver, copper, BTC)
0 of 1,788 tests pass; all sessions negative after fees. Not an edge anywhere yet. Final report: memory/inbox/multi-backtest.md (queue 160).

## 2026-12-14 volume signals
Added to markets/multi_backtest.py (spike, high/low round volume). Per-minute volume comes from the Kalshi candles. Result: memory/inbox/multi-backtest-volume.md.

## 2026-12-15 stale quote warning
Ticks field k (Kalshi markets list) is up to 45 s old; use ob (order book, ~1 s) for any study of prices. Oracle (spot vs target, time left, volatility) is well calibrated to Kalshi: no big edge; best lead +3.5c per contract (not proven). Point of control: no edge. See changelog 2026-12-15 14:50.

## 2026-12-18 What the crowd does (public web only; Kylar wants the agent to copy and test it)
Search found no TikTok, Discord or X posts directly (those are mostly private or video). What public pages and open-source bots say:
- PREVIOUS: bet the same side as the last round. PREVIOUS_2: same but only if the price is 45c or less. (Simple Kalshi Bot)
- MOMENTUM 60 s and MOMENTUM_15 (15-minute move on Coinbase), CONSENSUS (previous and momentum agree), value entries at 45c or less. (Simple Kalshi Bot, 7 paper strategies)
- Timing guides (Polymarket bots, same market shape): best entries minute 2-5 (momentum confirmed), continuation minute 6-10, avoid the last 2-3 minutes (noise). Already covered by our ENTRY_AFTER tests.
- Late certainty: when spot is far from the strike with about 2 minutes left, the unlikely side is mispriced; bots sell or avoid it. Same idea as our oracle gap rule (edge10 wallets).
- Spot vs prediction price lag ("momentum lag arbitrage") and cross-venue (Polymarket vs Kalshi) gaps. We have lag.py; cross-venue not built.
- Open-source bot (hamad-khawaja): directional plus market making (8c spread) plus ride-to-settlement, 20% stop loss, min model confidence 0.62.
- Order-book tools: tick velocity, spread compression, liquidity imbalance, 5-minute market as early warning for the 15-minute one (Polymarket has 5-minute markets).
- Paid signal rooms exist (GhostKalshi on Discord, invite-only TradingView script): contents not public, cannot be checked.
- Evidence against: botforkalshi tested 6,298 windows, buying the leading side at the ask lost after fees at every entry time.
Status of each: PREVIOUS / PREVIOUS_2 / MOMENTUM_15 / CONSENSUS = NOT yet wallets (next to build). Candle momentum, timing, edge10 = already running. Market making and cross-venue = not built.

## Plan agreed 2026-12-18 (voice, Kylar)
1. One shared signal feed computed on the Pi (signals.json) that the Cockpit page and the agent both read, so anything shown to Kylar can be tested by the agent.
2. New practice wallets for each crowd strategy above, judged forward on unseen rounds like the rest.
3. Weekly scout task scans public pages for new strategies and files them here. Kylar sends links for anything private (TikTok, Discord, X).

## 2026-12-18 Creators Kylar follows (names as heard by voice; spellings unconfirmed)
- Ryo (Discord, VIP, many trust him; heard as "RYO Collar").
- Snoopy and Money Mikes / "Miegs" (same Discord, VIP about $100). The tapesurf screenshot Kylar sent (Dec 3 stream "Snoopy x Miegs x Austin") shows their setup: order-book heatmap, volume profile (VPVR), aggregated trade tape, plus TradingView.
- Bear Kitty Calls (semi-popular, lost some callers, may improve).
- Kylar's ranking: Ryo and Snoopy best, Bear Kitty third. Their calls and VIP rooms are private; treat win-rate claims as marketing until our data agrees. Only their named signals are useful, and we test those.
- Public search on these names found nothing. Public things found instead: QuarterEdge (Discord, one STATUS word per round), StrikeLine BTC (Discord and bot site), Quant Boris (paid Whop, 15-minute BTC and gold calls), Algo Traders Club (Skool, "Satoshi" bot on Coinbase price), GhostKalshi. A Kalshi-Discord essay (Substack "Problems with Probability") says people there often think they found the secret sauce. One Polymarket bot article says the 5-minute market reacts earlier than the 15-minute one (idea: Kalshi has no 5-minute BTC? check). One unverified doc claims Kalshi market makers reprice 1-3 minutes late.
- Need from Kylar: links or screenshots of creator posts/streams; transcripts if a tool is chosen.

## 2026-12-20 Scout log (public web only; no logins, no Reddit)
Ranked by how many sources use the signal. Nothing here has a verified, after-fee, live result. Our wallet names come from markets/sim.py.

1. Momentum / spot move confirmed in-window (5 sources: Simple Kalshi Bot, benjamin_cup guide, lkto1m, manja316, polyclawd; hamad-khawaja earlier). Claims: buy the side BTC is moving toward after a move of 0.2 to 0.4% (benjamin_cup: +/-0.4% after minute 3; manja316: above 0.20% at minute 8 to 12). Evidence: manja316 live 8 days, momentum trades net NEGATIVE; benjamin_cup has none. Ours: v_mom3_100, v_mom15_100 (running). Test idea: add a move-size threshold sweep (0.2 / 0.3 / 0.4%) to v_mom3_100.
2. Entry timing minutes 2 to 5, no entries in the last 90 s to 3 min (4 sources: benjamin_cup, lkto1m "first 30-90 s of the 5m candle, none after T-90 s", clawd notes "minutes 4 to 10", polyclawd skips under 2 min left). Evidence: none measured. Ours: ENTRY_AFTER tests, v_early100, v_late100. Test idea: hard cutoff at T-90 s on every wallet.
3. Skip the 40 to 60c middle, avoid cheap-looking entries above 72c (benjamin_cup avoids 0.40 to 0.60; manja316 MAX_ENTRY_PRICE 0.72; lkto1m avg entry 75c with 75% break-even). Evidence: none independent. Ours: v_prev45_100 (45c or less), v_hold_s250_cheap100. Test idea: price-band buckets on all closed rounds, win rate vs price.
4. Multi-timeframe filter: 1h trend gate, 15m confirm, 5m entry (2 sources: lkto1m, vitoshi 1h filter). Evidence: lkto1m claims 77% over 11,717 trades, net only $292 all-time, no fees given, 15m not split out, self-reported. Ours: not built. Test idea: gate our candle wallets by sign of the last 60 one-minute candles.
5. Candle patterns (bearish engulfing, pin bar, EMA undershoot) with session filter (vitoshi, Kalshi KXSOL15M, not BTC). Claims backtest 97 trades, 75% win, +$330, but tuned in sample, and the live run lost $323 in 5 trades. Ours: v_engulf100. Test idea: add pin bar and a session-only (NY after hours) variant of v_engulf100.
6. RSI(10) plus MA 5/20 cross plus momentum, confidence 0.65 (polyclawd). Claims 17 of 23 wins, $100 to $347 in one night; the page's own numbers do not reconcile, no backtest. Ours: not built. Test idea: RSI(10) extreme wallet, judge at 100 rounds.
7. Late snipe at minute 13 buying 93 to 97c, and late momentum (manja316). Live result: both net negative. Ours: v_snipe, v_late100. Matches our edge10 view; low priority.
8. Binary arb: buy UP and DOWN when the pair costs under $1 (manja316: 98 trades, 97% win, profitable; half-fill losses up to -$20.75; fees not mentioned). Polymarket shape. Ours: not built. Test idea: scan Kalshi yes_ask + no_ask < 100c minus fee per round in the recorder; log how often it occurs.
9. Fade a sharp price jump, two-leg hedge on a drop (kucoin/BitPush 4-day backtest 86% ROI, aggressive settings -50%; chudi.dev tested fade-the-jump on 193,826 fills and lost every reading). Evidence against.
10. Order flow imbalance, funding rate, ETH lead, HMM regimes, XGBoost (clawd research notes, Feb 2026). Pure proposals; its "expected edge" percentages are estimates and its "1 to 3 minute lag" claim is not measured. Ours: lag.py covers spot lag only. Test idea: ETH-leads-BTC 1-minute lag wallet.

Strongest honest evidence found: chudi.dev (Kalshi 15m crypto, paper replays plus 14 live fills, bot stopped): favorites won 93.26% of 7,970 windows but the price already reflected it; fade-the-jump lost on 193,826 fills; quote-both-sides on BNB (96,664 fills, 34 days) had zero winning days, about -2c per fill. Taker fee formula quoted there: 0.07 x contracts x P x (1-P), maker fee 0 (NOT CONFIRMED by us; check Kalshi's fee schedule). Same as botforkalshi's earlier 6,298-window loss. Takeaway: every public claim of a win rate is self-reported; nothing beats the fee-adjusted price in independent tests.
Unreadable this run: github.com/aulekator/Polymarket-BTC-15-Minute-Trading-Bot (fetch failed). No TikTok, X or Discord content was reachable.
Sources: https://dev.to/lkto1m/my-polymarket-trading-bot-strategy-across-11717-trades-5m15m1h-framework-explained-3gbl , https://dev.to/manja316/176-trades-on-polymarket-what-my-bot-actually-made-its-not-what-you-think-1nab , https://dev.to/vitoshi/we-lost-323-then-we-found-a-75-win-rate-heres-everything-that-happened-26bl , https://clawd-7k1.pages.dev/doc/projects__kalshi-crypto-scalping , https://clawd-7k1.pages.dev/doc/projects__quant-techniques-research , https://chudi.dev/blog/kalshi-trading-bot , https://dev.to/benjamin_cup/the-best-15-minute-polymarket-trading-bot-strategy-2026-guide-2d8a , https://www.kucoin.com/news/flash/polymarket-bot-achieves-86-roi-in-backtesting , https://github.com/27lnn/polyclawd

## 2026-12-27 Scout log (public web only; no logins, no Reddit)
Only NEW items since the 12-20 log. Page dates are the stored-copy dates the reader reported. Still no verified after-fee live profit on a meaningful sample anywhere. Wallet names from markets/sim.py KEEP_VARIANTS.

1. Fast spot move as trigger, then buy the matching side (3 new sources, 7 seen in total with the 12-20 log): chudi.dev Binance pipeline (fires on a 0.3% move inside a rolling 60 s window, blocks same-direction re-entry for 120 s, skips if under 30 s left; says the guard removes about 30 to 40% of signals; "62% of signals in range" with no sample size, no P&L, copy dated 2026-10-21); pmtraderadam (breakout after range compression, spot vs Polymarket mid gap of "3-5%+", claims 50 to 150% per trade, page itself says unverified); chudi.dev 7-trade log (right side 6 of 7, net about -$1.36, one -$3.91 loss, 20 buy attempts but only 7 filled, copy dated 2026-12-26, author calls it a tiny sample and sells a kit). Ours: v_lag100, v_early100, v_mom15_100 (running). Test idea: in v_lag100 use a 60 s rolling move (0.3%) instead of since-open, plus a 120 s same-side cooldown; log how many signals never get a fill at our limit price.
2. Near-certain side bought very late (3 new sources: roswelly/casatrick, fatherson six-types, seanrobenalt Rust bot "fast-close" under 60 s at 90 to 97c). Only measured number: roswelly 22 trades, 22 wins, +$37.84 (about 3.8%), but its own "Losses: -$13.5" line contradicts 22 wins, fees not stated, copy dated 2026-12-02, author says 22 is too few. seanrobenalt repo description says "it lost me $100". Independent evidence AGAINST: botforkalshi 90 to 99c buys, 5,787 windows, 93.35% won at an average 93.1c, net -0.19c (unrounded fee) or -0.74c (whole-cent fee). Ours: v_snipe, v_late100. Test idea: none new; just keep v_snipe as the control, low priority.
3. Binary arbitrage, buy UP and DOWN when the pair costs under $1 (3 more sources: xniiinx "< 0.995" threshold, seanrobenalt COMBINED_MAX_PRICE, fatherson pure arbitrage). Claims only: "multiple times per hour", no counts, no fee numbers, xniiinx repo "coming soon". Ours: not built. Test idea unchanged from 12-20 (#8): log in the recorder how often Kalshi yes_ask + no_ask is under 100c minus the fee, with the fee at 0.07 x P x (1-P) per side.
4. Seven-indicator vote (TradingView "Kalshi 15m BTC Intel", copy dated 2026-12-23): EMA 27/63 on 1 m, RSI(14) on 3 m with 55/45 levels, volume surge at least 1.5x, 15-minute move, micro momentum, acceleration, tick trend; output confidence x/7. No results; the author says "a regime classifier, not a prediction" and "no indicator wins consistently on 15-minute binaries". Ours: v_multi100 and v_consensus100 are the nearest, not the same. Test idea: wallet that bets only when at least 6 of the 7 agree, judged at 100 rounds.
5. Cross-timeframe and order imbalance as filters (fatherson list; names only, no data, "analyzing 1,000 profitable bots" with no method shown). Same as 12-20 #4 and #10. No new test.
6. Resting limit orders (maker) instead of taker. botforkalshi: backtest ceiling +1.49c per contract assuming every order fills; paper on NEAR, DOGE, SOL, ZEC 815 contracts lost about 5.87c each; 207 live contracts lost about 5.79c each (not BTC). Our own chudi note on 12-20 agrees (BNB, about -2c per fill). Ours: none; we take the ask. Test idea: in the recorder log whether a bid-side limit at the best bid would have filled before the round ended, to measure the fill problem before building anything.

Fee check: the formula 0.07 x contracts x P x (1-P), maker 0, now appears on two pages (chudi.dev, botforkalshi), both sellers or bot builders. Still NOT CONFIRMED against Kalshi's own fee schedule; I did not open it this run. botforkalshi also shows whole-cent rounding turns a -0.42c result into -0.88c, so our sim should round fees up per fill like the exchange, if it does not already (NOT CHECKED).

Strongest evidence this run: botforkalshi, 6,298 settled Kalshi windows (2026-06-09 to 08-15, re-run on 6,303 in October with the same figures within 0.03c): buying the leader at the ask and holding was +0.67c before fees and about -0.88c after (t = -3.08); all 8 entry times negative with whole-cent fees. It is a vendor page that sells a bot, so treat it as one source, but it matches the 12-18 botforkalshi and 12-20 chudi.dev numbers. Nothing found in any source beats the fee-adjusted price.
Unreadable or unreached: no TikTok, X, Discord or Reddit content. pmtraderadam, xniiinx and fatherson copies had no dates. The 12-20 aulekator GitHub bot was not retried.
Sources: https://dev.to/pmtraderadam/farming-15-minute-polymarket-crypto-markets-momentum-lag-arbitrage-1of2 , https://dev.to/xniiinx/just-built-a-dutch-book-arbitrage-bot-for-polymarkets-15-minute-crypto-markets-i7b , https://dev.to/roswelly/i-built-a-polymarket-trading-bot-that-tries-to-capture-the-last-60-seconds-of-market-inefficiency-4ki9 , https://chudi.dev/blog/polymarket-btc-up-down-bot , https://dev.to/chudi_nnorukam/binance-to-polymarket-building-a-real-time-momentum-signal-pipeline-kmp , https://www.botforkalshi.com/blog/kalshi-15-minute-bitcoin-markets.md , https://pl.tradingview.com/script/dt0pHc5W-Kalshi-15m-BTC-Intel/ , https://github.com/seanrobenalt/kalshi-bot , https://dev.to/fatherson/6-types-of-profitable-polymarket-bots-on-short-crypto-updown-markets-3egp
