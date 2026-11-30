# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-11-30 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1286973.86 | 0.7000 / 0.7100 | 59565.38 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 12871.86 | 0.4500 / 0.4600 | 553.41 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 0.00 | 0.0000 / 0.0600 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 19669.49 | 0.7600 / 0.7800 | 0.058207 | CF Benchmarks |
| KXETH15M | ETH 15 min | 83604.84 | 0.8500 / 0.8600 | 1660.79 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 10244.35 | 0.3500 / 0.3600 | 66.1942 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 14167.55 | 0.3800 / 0.3900 | 3.0081 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 54417.58 | 0.6400 / 0.6500 | 71.4805 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 39390.90 | 0.3600 / 0.3700 | 0.9406 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 13291.34 | 0.9840 / 0.9850 | 759.9836 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Nov 30, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on November 30, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3564 | 37.5 | 48% | 78% (3438) | 82% (3472) | 87% (3500) | 91% (3527) | 0.128 | 0.093 | 1286973.86 |
| KXBNB15M | 3563 | 37.5 | 49% | 79% (3457) | 84% (3478) | 89% (3511) | 92% (3531) | 0.120 | 0.082 | 12871.86 |
| KXDOGE15M | 3563 | 37.5 | 49% | 78% (3479) | 83% (3483) | 89% (3503) | 92% (3533) | 0.119 | 0.083 | 19669.49 |
| KXETH15M | 3562 | 37.5 | 49% | 79% (3464) | 83% (3476) | 89% (3521) | 92% (3534) | 0.124 | 0.085 | 83604.84 |
| KXHYPE15M | 3512 | 37.0 | 48% | 79% (3397) | 84% (3429) | 89% (3465) | 92% (3478) | 0.122 | 0.082 | 10244.35 |
| KXNEAR15M | 3512 | 37.0 | 47% | 80% (3422) | 83% (3453) | 88% (3476) | 92% (3480) | 0.122 | 0.084 | 14167.55 |
| KXSOL15M | 3511 | 37.0 | 48% | 79% (3400) | 84% (3450) | 88% (3475) | 91% (3475) | 0.120 | 0.085 | 54417.58 |
| KXXRP15M | 3511 | 37.0 | 50% | 79% (3426) | 83% (3424) | 88% (3467) | 92% (3481) | 0.121 | 0.086 | 39390.90 |
| KXZEC15M | 3510 | 37.0 | 48% | 80% (3417) | 82% (3442) | 88% (3470) | 92% (3479) | 0.125 | 0.083 | 13291.34 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1692) | 49% (1866) | 46% / 50% | 46% / 48% |
| KXBNB15M | 50% (1735) | 48% (1822) | 51% / 48% | 48% / 48% |
| KXDOGE15M | 48% (1734) | 49% (1823) | 46% / 50% | 49% / 48% |
| KXETH15M | 47% (1733) | 51% (1823) | 45% / 52% | 48% / 50% |
| KXHYPE15M | 48% (1699) | 49% (1807) | 48% / 48% | 48% / 49% |
| KXNEAR15M | 46% (1658) | 48% (1848) | 46% / 49% | 47% / 48% |
| KXSOL15M | 47% (1695) | 49% (1810) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (1735) | 51% (1770) | 47% / 53% | 49% / 49% |
| KXZEC15M | 46% (1689) | 50% (1815) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1103 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 538 | 26% | 29c | -3c |
| KXBTC15M | 40-60c | 453 | 50% | 50c | +1c |
| KXBTC15M | 60-80c | 458 | 66% | 70c | -5c |
| KXBTC15M | 80-100c | 1012 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1167 | 8% | 7c | +1c |
| KXBNB15M | 20-40c | 464 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 404 | 49% | 50c | -1c |
| KXBNB15M | 60-80c | 445 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1083 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1138 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 471 | 29% | 30c | -1c |
| KXDOGE15M | 40-60c | 400 | 51% | 50c | +1c |
| KXDOGE15M | 60-80c | 464 | 66% | 70c | -4c |
| KXDOGE15M | 80-100c | 1090 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1158 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 482 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 402 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 475 | 69% | 71c | -1c |
| KXETH15M | 80-100c | 1045 | 93% | 93c | -0c |
| KXHYPE15M | 0-20c | 1149 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 454 | 27% | 29c | -2c |
| KXHYPE15M | 40-60c | 392 | 49% | 50c | -1c |
| KXHYPE15M | 60-80c | 425 | 69% | 70c | -1c |
| KXHYPE15M | 80-100c | 1092 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1161 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 490 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 377 | 45% | 50c | -5c |
| KXNEAR15M | 60-80c | 427 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1057 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1134 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 478 | 28% | 29c | -0c |
| KXSOL15M | 40-60c | 368 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 454 | 68% | 71c | -3c |
| KXSOL15M | 80-100c | 1077 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1147 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 432 | 32% | 29c | +3c |
| KXXRP15M | 40-60c | 401 | 50% | 49c | +0c |
| KXXRP15M | 60-80c | 418 | 69% | 71c | -2c |
| KXXRP15M | 80-100c | 1113 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1149 | 8% | 7c | +0c |
| KXZEC15M | 20-40c | 460 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 395 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 423 | 65% | 71c | -6c |
| KXZEC15M | 80-100c | 1083 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1322 | -9c (338) | +2c (377) | -10c / +4c | -8c / -1c |
| KXDOGE15M | 1345 | -5c (367) | +2c (433) | -5c / -0c | -6c / +4c |
| KXETH15M | 1359 | -4c (333) | +3c (362) | -5c / -0c | -2c / +6c |
| KXHYPE15M | 1286 | -6c (406) | -2c (424) | -5c / -0c | -7c / -3c |
| KXNEAR15M | 1306 | -5c (440) | +0c (429) | -5c / +1c | -5c / -0c |
| KXSOL15M | 1309 | -6c (361) | -2c (391) | -4c / -0c | -8c / -3c |
| KXXRP15M | 1264 | -2c (366) | +0c (416) | -2c / +4c | -1c / -4c |
| KXZEC15M | 1287 | -6c (390) | -0c (435) | -5c / -1c | -7c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
