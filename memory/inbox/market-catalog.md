# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-16 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1040460.22 | 0.3600 / 0.3700 | 43740.44 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 14708.27 | 0.1400 / 0.1500 | 426.57 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 209.56 | 0.0000 / 0.0300 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 16360.97 | 0.1900 / 0.2100 | 0.043668 | CF Benchmarks |
| KXETH15M | ETH 15 min | 47517.48 | 0.3300 / 0.3400 | 1366.72 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 18038.09 | 0.9910 / 0.9920 | 63.6822 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 14605.64 | 0.3900 / 0.4000 | 2.2668 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 19881.50 | 0.3200 / 0.3300 | 55.2063 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 32299.10 | 0.3900 / 0.4000 | 0.7387 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 24538.47 | 0.8900 / 0.9000 | 612.9405 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 16, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 16, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 5084 | 53.5 | 48% | 78% (4908) | 82% (4956) | 88% (5002) | 91% (5030) | 0.130 | 0.091 | 1040460.22 |
| KXBNB15M | 5083 | 53.5 | 49% | 80% (4933) | 84% (4960) | 89% (5016) | 92% (5035) | 0.120 | 0.082 | 14708.27 |
| KXDOGE15M | 5083 | 53.5 | 49% | 78% (4951) | 83% (4975) | 89% (5007) | 92% (5037) | 0.122 | 0.085 | 16360.97 |
| KXETH15M | 5082 | 53.5 | 48% | 79% (4932) | 83% (4964) | 89% (5027) | 92% (5034) | 0.121 | 0.083 | 47517.48 |
| KXHYPE15M | 5032 | 53.0 | 49% | 79% (4861) | 84% (4924) | 88% (4962) | 92% (4982) | 0.121 | 0.084 | 18038.09 |
| KXNEAR15M | 5032 | 53.0 | 47% | 79% (4896) | 83% (4937) | 88% (4977) | 91% (4988) | 0.123 | 0.085 | 14605.64 |
| KXSOL15M | 5031 | 53.0 | 48% | 78% (4863) | 83% (4931) | 88% (4973) | 90% (4977) | 0.123 | 0.088 | 19881.50 |
| KXXRP15M | 5031 | 53.0 | 49% | 77% (4899) | 82% (4905) | 88% (4963) | 92% (4984) | 0.124 | 0.087 | 32299.10 |
| KXZEC15M | 5030 | 53.0 | 48% | 80% (4893) | 83% (4933) | 89% (4975) | 92% (4988) | 0.123 | 0.081 | 24538.47 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2427) | 49% (2649) | 46% / 49% | 48% / 49% |
| KXBNB15M | 49% (2467) | 48% (2608) | 49% / 48% | 49% / 47% |
| KXDOGE15M | 48% (2471) | 50% (2604) | 46% / 50% | 49% / 49% |
| KXETH15M | 47% (2462) | 50% (2612) | 46% / 51% | 49% / 49% |
| KXHYPE15M | 48% (2445) | 49% (2579) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2375) | 48% (2649) | 46% / 48% | 46% / 48% |
| KXSOL15M | 47% (2420) | 49% (2603) | 46% / 50% | 49% / 48% |
| KXXRP15M | 47% (2467) | 51% (2556) | 48% / 51% | 47% / 51% |
| KXZEC15M | 46% (2411) | 49% (2611) | 46% / 51% | 47% / 48% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1591 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 766 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 620 | 50% | 50c | +1c |
| KXBTC15M | 60-80c | 677 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1430 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1662 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 680 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 568 | 51% | 50c | +1c |
| KXBNB15M | 60-80c | 642 | 69% | 70c | -2c |
| KXBNB15M | 80-100c | 1531 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1613 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 700 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 570 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 679 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1521 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1643 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 702 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 566 | 46% | 50c | -4c |
| KXETH15M | 60-80c | 657 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1514 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1631 | 7% | 7c | +0c |
| KXHYPE15M | 20-40c | 665 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 571 | 49% | 50c | -0c |
| KXHYPE15M | 60-80c | 614 | 70% | 70c | +0c |
| KXHYPE15M | 80-100c | 1551 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1666 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 691 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 549 | 47% | 50c | -3c |
| KXNEAR15M | 60-80c | 632 | 64% | 70c | -6c |
| KXNEAR15M | 80-100c | 1494 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1615 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 701 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 560 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 664 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1491 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1613 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 661 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 606 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 597 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1554 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1647 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 687 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 546 | 50% | 50c | -1c |
| KXZEC15M | 60-80c | 630 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1520 | 93% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1901 | -7c (487) | +2c (545) | -9c / +3c | -4c / +2c |
| KXDOGE15M | 1959 | -6c (550) | +2c (639) | -6c / +1c | -7c / +3c |
| KXETH15M | 1926 | -4c (462) | +1c (536) | -4c / +2c | -4c / -0c |
| KXHYPE15M | 1866 | -4c (595) | -1c (625) | -5c / -0c | -2c / -1c |
| KXNEAR15M | 1885 | -5c (632) | +1c (649) | -5c / +2c | -6c / +1c |
| KXSOL15M | 1935 | -4c (550) | -1c (593) | -7c / +1c | -1c / -3c |
| KXXRP15M | 1878 | -4c (544) | +0c (627) | -4c / +2c | -5c / -1c |
| KXZEC15M | 1872 | -5c (591) | +0c (655) | -7c / +0c | -3c / -0c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
