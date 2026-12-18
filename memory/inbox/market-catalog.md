# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-18 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1409012.71 | 0.8700 / 0.8800 | 44220.43 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 10081.28 | 0.8700 / 0.8800 | 430.19 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 161.90 | 0.0300 / 0.0800 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 28803.30 | 0.9320 / 0.9340 | 0.045652 | CF Benchmarks |
| KXETH15M | ETH 15 min | 35429.68 | 0.9450 / 0.9460 | 1423.95 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 24833.77 | 0.1000 / 0.1100 | 63.2926 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 14710.34 | 0.4700 / 0.4800 | 2.2325 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 18216.47 | 0.7100 / 0.7200 | 54.9435 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 28640.87 | 0.6700 / 0.6800 | 0.7563 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 14951.03 | 0.1900 / 0.2000 | 636.8511 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 18, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 18, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 5268 | 55.5 | 48% | 78% (5089) | 82% (5136) | 88% (5182) | 91% (5210) | 0.129 | 0.091 | 1409012.71 |
| KXBNB15M | 5267 | 55.5 | 49% | 79% (5114) | 84% (5143) | 89% (5198) | 91% (5214) | 0.120 | 0.082 | 10081.28 |
| KXDOGE15M | 5267 | 55.5 | 49% | 78% (5130) | 83% (5158) | 89% (5189) | 92% (5216) | 0.122 | 0.086 | 28803.30 |
| KXETH15M | 5266 | 55.5 | 49% | 79% (5113) | 83% (5147) | 89% (5210) | 92% (5217) | 0.121 | 0.083 | 35429.68 |
| KXHYPE15M | 5216 | 55.0 | 49% | 79% (5040) | 84% (5098) | 88% (5144) | 92% (5164) | 0.122 | 0.084 | 24833.77 |
| KXNEAR15M | 5216 | 55.0 | 47% | 79% (5075) | 83% (5115) | 88% (5160) | 91% (5172) | 0.123 | 0.085 | 14710.34 |
| KXSOL15M | 5215 | 55.0 | 48% | 79% (5042) | 83% (5112) | 88% (5157) | 90% (5157) | 0.123 | 0.088 | 18216.47 |
| KXXRP15M | 5215 | 55.0 | 49% | 78% (5080) | 83% (5086) | 88% (5146) | 92% (5165) | 0.123 | 0.087 | 28640.87 |
| KXZEC15M | 5214 | 55.0 | 48% | 80% (5070) | 83% (5113) | 89% (5155) | 92% (5172) | 0.123 | 0.082 | 14951.03 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2515) | 49% (2744) | 46% / 48% | 48% / 49% |
| KXBNB15M | 49% (2555) | 48% (2703) | 49% / 48% | 49% / 48% |
| KXDOGE15M | 48% (2566) | 50% (2692) | 46% / 50% | 50% / 50% |
| KXETH15M | 47% (2558) | 50% (2699) | 46% / 50% | 49% / 49% |
| KXHYPE15M | 49% (2543) | 49% (2664) | 47% / 49% | 50% / 49% |
| KXNEAR15M | 46% (2461) | 48% (2746) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2508) | 49% (2698) | 46% / 50% | 49% / 48% |
| KXXRP15M | 48% (2559) | 51% (2647) | 47% / 51% | 48% / 51% |
| KXZEC15M | 47% (2503) | 50% (2702) | 46% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1642 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 796 | 28% | 29c | -2c |
| KXBTC15M | 40-60c | 640 | 50% | 50c | -0c |
| KXBTC15M | 60-80c | 710 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1480 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1713 | 7% | 7c | -0c |
| KXBNB15M | 20-40c | 706 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 588 | 50% | 50c | +0c |
| KXBNB15M | 60-80c | 669 | 68% | 70c | -2c |
| KXBNB15M | 80-100c | 1591 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1658 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 734 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 593 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 706 | 69% | 71c | -1c |
| KXDOGE15M | 80-100c | 1576 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1696 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 725 | 31% | 29c | +1c |
| KXETH15M | 40-60c | 586 | 46% | 50c | -3c |
| KXETH15M | 60-80c | 690 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1569 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1686 | 7% | 7c | +0c |
| KXHYPE15M | 20-40c | 689 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 600 | 50% | 50c | +1c |
| KXHYPE15M | 60-80c | 638 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1603 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1716 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 725 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 573 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 662 | 65% | 70c | -6c |
| KXNEAR15M | 80-100c | 1540 | 93% | 93c | +0c |
| KXSOL15M | 0-20c | 1669 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 727 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 584 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 691 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1544 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1666 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 684 | 32% | 29c | +3c |
| KXXRP15M | 40-60c | 630 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 624 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1611 | 93% | 93c | +0c |
| KXZEC15M | 0-20c | 1696 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 716 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 572 | 49% | 50c | -1c |
| KXZEC15M | 60-80c | 658 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1572 | 93% | 93c | -0c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1974 | -6c (504) | +2c (566) | -9c / +3c | -4c / +1c |
| KXDOGE15M | 2043 | -5c (574) | +2c (667) | -6c / +1c | -5c / +3c |
| KXETH15M | 2002 | -4c (480) | +1c (559) | -4c / +2c | -4c / -1c |
| KXHYPE15M | 1943 | -3c (618) | -1c (654) | -6c / -1c | -1c / -1c |
| KXNEAR15M | 1973 | -5c (653) | +1c (681) | -5c / +2c | -6c / +1c |
| KXSOL15M | 2012 | -4c (569) | -2c (617) | -7c / +0c | -0c / -4c |
| KXXRP15M | 1952 | -4c (562) | +1c (653) | -4c / +2c | -4c / -0c |
| KXZEC15M | 1955 | -4c (620) | -0c (684) | -7c / +0c | -2c / -0c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
