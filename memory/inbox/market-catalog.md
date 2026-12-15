# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-15 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1987321.99 | 0.7800 / 0.7900 | 45212.53 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 5900.38 | 0.5300 / 0.5400 | 427.9 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 0.04 | 0.0000 / 0.0400 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 11923.76 | 0.9610 / 0.9620 | 0.044746 | CF Benchmarks |
| KXETH15M | ETH 15 min | 92492.51 | 0.8300 / 0.8400 | 1383.77 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 16169.51 | 0.2900 / 0.3000 | 60.2331 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 8730.07 | 0.3600 / 0.3700 | 2.2853 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 25330.83 | 0.8000 / 0.8100 | 55.5288 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 28710.88 | 0.5200 / 0.5300 | 0.7447 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 21080.80 | 0.6700 / 0.6800 | 623.6342 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 15, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 15, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4988 | 52.5 | 48% | 78% (4814) | 82% (4862) | 88% (4908) | 91% (4935) | 0.130 | 0.091 | 1987321.99 |
| KXBNB15M | 4987 | 52.5 | 49% | 80% (4840) | 84% (4865) | 89% (4922) | 92% (4940) | 0.120 | 0.082 | 5900.38 |
| KXDOGE15M | 4987 | 52.5 | 49% | 78% (4858) | 83% (4881) | 89% (4911) | 92% (4943) | 0.122 | 0.085 | 11923.76 |
| KXETH15M | 4986 | 52.5 | 48% | 79% (4838) | 83% (4870) | 89% (4932) | 92% (4938) | 0.122 | 0.083 | 92492.51 |
| KXHYPE15M | 4936 | 52.0 | 49% | 79% (4766) | 84% (4832) | 88% (4870) | 92% (4887) | 0.122 | 0.083 | 16169.51 |
| KXNEAR15M | 4936 | 52.0 | 47% | 79% (4801) | 83% (4845) | 88% (4883) | 92% (4893) | 0.123 | 0.085 | 8730.07 |
| KXSOL15M | 4935 | 52.0 | 48% | 78% (4768) | 83% (4836) | 88% (4880) | 91% (4882) | 0.123 | 0.087 | 25330.83 |
| KXXRP15M | 4935 | 52.0 | 49% | 77% (4806) | 82% (4810) | 88% (4868) | 92% (4890) | 0.125 | 0.087 | 28710.88 |
| KXZEC15M | 4934 | 52.0 | 48% | 80% (4801) | 83% (4839) | 89% (4880) | 92% (4892) | 0.123 | 0.082 | 21080.80 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2382) | 49% (2598) | 46% / 49% | 48% / 49% |
| KXBNB15M | 49% (2420) | 48% (2559) | 49% / 48% | 50% / 48% |
| KXDOGE15M | 48% (2422) | 49% (2557) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2415) | 50% (2563) | 45% / 51% | 49% / 49% |
| KXHYPE15M | 48% (2401) | 49% (2527) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2330) | 48% (2598) | 46% / 48% | 46% / 48% |
| KXSOL15M | 47% (2374) | 49% (2553) | 46% / 50% | 49% / 48% |
| KXXRP15M | 47% (2413) | 51% (2514) | 48% / 51% | 47% / 50% |
| KXZEC15M | 47% (2369) | 49% (2557) | 47% / 51% | 47% / 48% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1558 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 754 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 608 | 50% | 50c | +1c |
| KXBTC15M | 60-80c | 666 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1402 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1629 | 7% | 7c | -0c |
| KXBNB15M | 20-40c | 670 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 559 | 51% | 50c | +1c |
| KXBNB15M | 60-80c | 630 | 69% | 70c | -2c |
| KXBNB15M | 80-100c | 1499 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1583 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 688 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 562 | 50% | 50c | -0c |
| KXDOGE15M | 60-80c | 665 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1489 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1607 | 7% | 7c | +0c |
| KXETH15M | 20-40c | 691 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 559 | 46% | 50c | -4c |
| KXETH15M | 60-80c | 651 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1478 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1600 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 654 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 558 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 604 | 70% | 70c | +0c |
| KXHYPE15M | 80-100c | 1520 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1634 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 675 | 31% | 29c | +1c |
| KXNEAR15M | 40-60c | 541 | 46% | 50c | -3c |
| KXNEAR15M | 60-80c | 619 | 64% | 70c | -6c |
| KXNEAR15M | 80-100c | 1467 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1585 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 686 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 553 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 646 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1465 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1582 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 649 | 33% | 29c | +3c |
| KXXRP15M | 40-60c | 597 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 586 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1521 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1614 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 677 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 532 | 50% | 50c | -0c |
| KXZEC15M | 60-80c | 618 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1493 | 93% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1870 | -6c (480) | +2c (538) | -10c / +3c | -3c / +2c |
| KXDOGE15M | 1925 | -6c (541) | +2c (626) | -5c / +1c | -7c / +4c |
| KXETH15M | 1902 | -4c (455) | +0c (528) | -4c / +2c | -4c / -1c |
| KXHYPE15M | 1832 | -4c (581) | -1c (613) | -5c / -1c | -2c / -1c |
| KXNEAR15M | 1848 | -5c (617) | +1c (637) | -5c / +2c | -4c / +0c |
| KXSOL15M | 1895 | -4c (540) | -1c (581) | -7c / -0c | -1c / -2c |
| KXXRP15M | 1846 | -4c (536) | -0c (618) | -4c / +2c | -5c / -2c |
| KXZEC15M | 1836 | -5c (577) | +0c (643) | -7c / +0c | -2c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
