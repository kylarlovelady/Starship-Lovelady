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
