# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-04 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1476534.76 | 0.0990 / 0.1000 | 51592.36 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 7188.73 | 0.0090 / 0.0100 | 504.25 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 32.88 | 0.0000 / 0.0200 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 9473.20 | 0.0360 / 0.0410 | 0.05575 | CF Benchmarks |
| KXETH15M | ETH 15 min | 88132.81 | 0.0310 / 0.0320 | 1581.13 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 4781.30 | 0.0370 / 0.0380 | 63.4925 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 9322.45 | 0.0190 / 0.0210 | 3.3004 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 34079.13 | 0.0040 / 0.0050 | 68.0198 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 38363.00 | 0.0040 / 0.0050 | 0.8262 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 17304.93 | 0.0640 / 0.0650 | 939.3449 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 4, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 4, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3940 | 41.5 | 47% | 78% (3801) | 82% (3841) | 87% (3871) | 91% (3899) | 0.130 | 0.092 | 1476534.76 |
| KXBNB15M | 3939 | 41.5 | 48% | 79% (3825) | 83% (3849) | 89% (3884) | 92% (3904) | 0.120 | 0.082 | 7188.73 |
| KXDOGE15M | 3939 | 41.5 | 49% | 78% (3841) | 83% (3850) | 89% (3874) | 92% (3908) | 0.120 | 0.083 | 9473.20 |
| KXETH15M | 3938 | 41.5 | 49% | 79% (3831) | 83% (3845) | 89% (3892) | 92% (3902) | 0.123 | 0.084 | 88132.81 |
| KXHYPE15M | 3888 | 41.0 | 48% | 79% (3763) | 84% (3799) | 88% (3833) | 92% (3849) | 0.123 | 0.084 | 4781.30 |
| KXNEAR15M | 3888 | 41.0 | 47% | 79% (3791) | 83% (3824) | 88% (3849) | 92% (3854) | 0.122 | 0.083 | 9322.45 |
| KXSOL15M | 3887 | 41.0 | 48% | 79% (3764) | 84% (3814) | 88% (3848) | 91% (3847) | 0.121 | 0.085 | 34079.13 |
| KXXRP15M | 3887 | 41.0 | 49% | 78% (3791) | 83% (3789) | 88% (3837) | 92% (3854) | 0.122 | 0.086 | 38363.00 |
| KXZEC15M | 3886 | 41.0 | 48% | 79% (3783) | 83% (3813) | 88% (3841) | 92% (3852) | 0.124 | 0.083 | 17304.93 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1860) | 48% (2073) | 45% / 49% | 47% / 47% |
| KXBNB15M | 49% (1904) | 47% (2028) | 50% / 48% | 49% / 47% |
| KXDOGE15M | 48% (1912) | 49% (2020) | 46% / 50% | 49% / 49% |
| KXETH15M | 47% (1908) | 50% (2023) | 45% / 52% | 48% / 49% |
| KXHYPE15M | 48% (1874) | 49% (2007) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (1838) | 48% (2043) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (1865) | 49% (2015) | 45% / 50% | 50% / 47% |
| KXXRP15M | 48% (1905) | 50% (1975) | 47% / 52% | 49% / 48% |
| KXZEC15M | 46% (1871) | 50% (2008) | 47% / 51% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1236 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 598 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 495 | 50% | 50c | -0c |
| KXBTC15M | 60-80c | 504 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 1107 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1304 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 520 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 446 | 50% | 50c | -0c |
| KXBNB15M | 60-80c | 486 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1183 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1257 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 525 | 29% | 30c | -1c |
| KXDOGE15M | 40-60c | 455 | 50% | 50c | -0c |
| KXDOGE15M | 60-80c | 512 | 67% | 70c | -3c |
| KXDOGE15M | 80-100c | 1190 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1286 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 535 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 437 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 532 | 68% | 71c | -2c |
| KXETH15M | 80-100c | 1148 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1285 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 498 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 445 | 49% | 50c | -1c |
| KXHYPE15M | 60-80c | 456 | 70% | 70c | -1c |
| KXHYPE15M | 80-100c | 1204 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1289 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 541 | 31% | 29c | +1c |
| KXNEAR15M | 40-60c | 417 | 45% | 50c | -4c |
| KXNEAR15M | 60-80c | 471 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1170 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1263 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 532 | 27% | 29c | -1c |
| KXSOL15M | 40-60c | 410 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 512 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1170 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1277 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 492 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 450 | 49% | 50c | -0c |
| KXXRP15M | 60-80c | 459 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1209 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1270 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 521 | 29% | 29c | +0c |
| KXZEC15M | 40-60c | 432 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 473 | 66% | 71c | -5c |
| KXZEC15M | 80-100c | 1190 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1461 | -8c (370) | +2c (419) | -10c / +3c | -6c / +1c |
| KXDOGE15M | 1502 | -6c (407) | +2c (490) | -6c / -1c | -5c / +5c |
| KXETH15M | 1505 | -4c (360) | +3c (409) | -6c / +1c | -2c / +5c |
| KXHYPE15M | 1415 | -5c (442) | -2c (469) | -5c / -1c | -5c / -2c |
| KXNEAR15M | 1441 | -4c (471) | -0c (487) | -5c / +2c | -4c / -2c |
| KXSOL15M | 1464 | -6c (402) | -2c (440) | -5c / -0c | -6c / -3c |
| KXXRP15M | 1414 | -2c (402) | +0c (468) | -2c / +4c | -3c / -3c |
| KXZEC15M | 1435 | -5c (434) | -0c (501) | -5c / -2c | -5c / +2c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
