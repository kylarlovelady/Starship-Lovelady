# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-17 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1732268.04 | 0.9850 / 0.9860 | 45229.7 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 17349.99 | 0.9040 / 0.9070 | 434.23 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 1315.89 | 0.0600 / 0.1000 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 34429.61 | 0.9840 / 0.9850 | 0.045682 | CF Benchmarks |
| KXETH15M | ETH 15 min | 105201.00 | 0.9930 / 0.9940 | 1411.75 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 19622.71 | 0.9900 / 0.9910 | 65.4983 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 13449.90 | 0.8900 / 0.9000 | 2.3172 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 48470.59 | 0.9950 / 0.9960 | 56.5123 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 58669.12 | 0.9940 / 0.9950 | 0.7581 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 18621.18 | 0.8000 / 0.8100 | 662.7132 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 17, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 17, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 5172 | 54.5 | 48% | 78% (4996) | 82% (5042) | 88% (5089) | 91% (5115) | 0.129 | 0.091 | 1732268.04 |
| KXBNB15M | 5171 | 54.5 | 49% | 79% (5020) | 84% (5047) | 89% (5104) | 91% (5121) | 0.120 | 0.082 | 17349.99 |
| KXDOGE15M | 5171 | 54.5 | 49% | 78% (5036) | 83% (5062) | 89% (5094) | 92% (5124) | 0.122 | 0.086 | 34429.61 |
| KXETH15M | 5170 | 54.5 | 49% | 79% (5019) | 83% (5051) | 89% (5115) | 92% (5122) | 0.121 | 0.083 | 105201.00 |
| KXHYPE15M | 5120 | 54.0 | 49% | 79% (4948) | 84% (5007) | 88% (5049) | 92% (5068) | 0.122 | 0.084 | 19622.71 |
| KXNEAR15M | 5120 | 54.0 | 47% | 79% (4979) | 83% (5023) | 88% (5064) | 91% (5076) | 0.123 | 0.086 | 13449.90 |
| KXSOL15M | 5119 | 54.0 | 48% | 78% (4950) | 83% (5017) | 88% (5061) | 90% (5063) | 0.124 | 0.089 | 48470.59 |
| KXXRP15M | 5119 | 54.0 | 49% | 77% (4986) | 82% (4991) | 88% (5051) | 92% (5069) | 0.124 | 0.087 | 58669.12 |
| KXZEC15M | 5118 | 54.0 | 48% | 80% (4977) | 83% (5018) | 89% (5063) | 92% (5076) | 0.123 | 0.081 | 18621.18 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2472) | 49% (2691) | 46% / 49% | 48% / 49% |
| KXBNB15M | 49% (2509) | 48% (2653) | 49% / 48% | 50% / 48% |
| KXDOGE15M | 48% (2523) | 50% (2639) | 46% / 50% | 50% / 50% |
| KXETH15M | 47% (2512) | 50% (2649) | 46% / 51% | 49% / 49% |
| KXHYPE15M | 49% (2492) | 49% (2619) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2419) | 48% (2692) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2463) | 49% (2647) | 46% / 50% | 49% / 48% |
| KXXRP15M | 47% (2513) | 51% (2597) | 48% / 51% | 47% / 51% |
| KXZEC15M | 47% (2460) | 50% (2649) | 46% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1613 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 781 | 28% | 29c | -2c |
| KXBTC15M | 40-60c | 628 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 693 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1457 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1685 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 695 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 577 | 50% | 50c | +1c |
| KXBNB15M | 60-80c | 653 | 69% | 70c | -2c |
| KXBNB15M | 80-100c | 1561 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1631 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 716 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 582 | 51% | 50c | +1c |
| KXDOGE15M | 60-80c | 694 | 69% | 71c | -2c |
| KXDOGE15M | 80-100c | 1548 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1667 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 715 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 574 | 47% | 50c | -3c |
| KXETH15M | 60-80c | 673 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1541 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1657 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 678 | 28% | 29c | -2c |
| KXHYPE15M | 40-60c | 584 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 627 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1574 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1684 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 712 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 561 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 646 | 65% | 70c | -6c |
| KXNEAR15M | 80-100c | 1517 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1637 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 712 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 575 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 677 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1518 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1634 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 674 | 33% | 29c | +3c |
| KXXRP15M | 40-60c | 617 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 612 | 67% | 71c | -3c |
| KXXRP15M | 80-100c | 1582 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1667 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 702 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 557 | 49% | 50c | -1c |
| KXZEC15M | 60-80c | 642 | 67% | 71c | -3c |
| KXZEC15M | 80-100c | 1550 | 93% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1936 | -7c (492) | +2c (557) | -9c / +3c | -4c / +2c |
| KXDOGE15M | 2002 | -5c (562) | +2c (652) | -6c / +2c | -5c / +3c |
| KXETH15M | 1963 | -4c (469) | +1c (546) | -4c / +2c | -4c / +0c |
| KXHYPE15M | 1905 | -3c (606) | -1c (639) | -5c / -1c | -2c / -0c |
| KXNEAR15M | 1932 | -5c (642) | +2c (666) | -5c / +2c | -6c / +1c |
| KXSOL15M | 1974 | -4c (558) | -2c (606) | -7c / +0c | -1c / -4c |
| KXXRP15M | 1917 | -4c (552) | +0c (641) | -4c / +2c | -5c / -1c |
| KXZEC15M | 1910 | -4c (601) | +0c (666) | -7c / +0c | -2c / +0c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
