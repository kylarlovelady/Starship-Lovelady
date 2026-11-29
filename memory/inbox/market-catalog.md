# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-11-29 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 878006.75 | 0.6700 / 0.6800 | 58380.36 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 10905.76 | 0.4100 / 0.4300 | 541.89 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 0.94 | 0.0000 / 0.0700 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 12350.16 | 0.5000 / 0.5100 | 0.055491 | CF Benchmarks |
| KXETH15M | ETH 15 min | 66092.64 | 0.8300 / 0.8400 | 1610.44 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 12014.73 | 0.6100 / 0.6400 | 61.3056 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 23169.75 | 0.2700 / 0.2900 | 2.8626 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 52276.40 | 0.7500 / 0.7600 | 69.3022 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 35519.34 | 0.3700 / 0.3800 | 0.9164 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 27503.52 | 0.4800 / 0.4900 | 694.1433 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Nov 29, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on November 29, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3468 | 36.5 | 47% | 78% (3345) | 82% (3381) | 87% (3404) | 90% (3432) | 0.128 | 0.093 | 878006.75 |
| KXBNB15M | 3467 | 36.5 | 49% | 79% (3362) | 83% (3384) | 89% (3417) | 92% (3435) | 0.121 | 0.083 | 10905.76 |
| KXDOGE15M | 3467 | 36.5 | 49% | 78% (3386) | 84% (3389) | 89% (3409) | 92% (3438) | 0.119 | 0.083 | 12350.16 |
| KXETH15M | 3466 | 36.5 | 49% | 79% (3370) | 83% (3381) | 89% (3427) | 92% (3440) | 0.124 | 0.085 | 66092.64 |
| KXHYPE15M | 3416 | 36.0 | 48% | 79% (3305) | 84% (3338) | 89% (3369) | 92% (3382) | 0.122 | 0.082 | 12014.73 |
| KXNEAR15M | 3416 | 36.0 | 47% | 80% (3328) | 83% (3359) | 88% (3380) | 92% (3387) | 0.121 | 0.084 | 23169.75 |
| KXSOL15M | 3415 | 36.0 | 48% | 79% (3307) | 84% (3355) | 88% (3379) | 91% (3379) | 0.120 | 0.085 | 52276.40 |
| KXXRP15M | 3415 | 36.0 | 49% | 79% (3331) | 83% (3330) | 88% (3372) | 92% (3385) | 0.122 | 0.087 | 35519.34 |
| KXZEC15M | 3414 | 36.0 | 48% | 79% (3324) | 82% (3349) | 88% (3375) | 92% (3383) | 0.125 | 0.083 | 27503.52 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1643) | 49% (1819) | 46% / 49% | 46% / 48% |
| KXBNB15M | 50% (1687) | 48% (1774) | 51% / 47% | 48% / 48% |
| KXDOGE15M | 47% (1680) | 49% (1781) | 47% / 50% | 48% / 49% |
| KXETH15M | 46% (1685) | 51% (1775) | 45% / 52% | 47% / 50% |
| KXHYPE15M | 48% (1645) | 49% (1765) | 48% / 48% | 47% / 49% |
| KXNEAR15M | 46% (1607) | 48% (1803) | 46% / 48% | 47% / 47% |
| KXSOL15M | 47% (1644) | 49% (1765) | 45% / 50% | 49% / 49% |
| KXXRP15M | 48% (1682) | 51% (1727) | 47% / 52% | 49% / 49% |
| KXZEC15M | 46% (1639) | 50% (1769) | 48% / 50% | 45% / 50% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1078 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 527 | 26% | 29c | -3c |
| KXBTC15M | 40-60c | 434 | 49% | 50c | -0c |
| KXBTC15M | 60-80c | 443 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 986 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1137 | 8% | 7c | +1c |
| KXBNB15M | 20-40c | 455 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 393 | 49% | 50c | -1c |
| KXBNB15M | 60-80c | 429 | 69% | 70c | -2c |
| KXBNB15M | 80-100c | 1053 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1114 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 456 | 29% | 29c | -0c |
| KXDOGE15M | 40-60c | 386 | 50% | 50c | -0c |
| KXDOGE15M | 60-80c | 453 | 66% | 70c | -4c |
| KXDOGE15M | 80-100c | 1058 | 93% | 93c | +1c |
| KXETH15M | 0-20c | 1128 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 468 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 391 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 457 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1022 | 93% | 93c | -0c |
| KXHYPE15M | 0-20c | 1126 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 437 | 28% | 29c | -2c |
| KXHYPE15M | 40-60c | 376 | 47% | 49c | -2c |
| KXHYPE15M | 60-80c | 411 | 69% | 70c | -1c |
| KXHYPE15M | 80-100c | 1066 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1134 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 475 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 363 | 44% | 50c | -5c |
| KXNEAR15M | 60-80c | 416 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1028 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1106 | 7% | 7c | -0c |
| KXSOL15M | 20-40c | 464 | 28% | 29c | -1c |
| KXSOL15M | 40-60c | 357 | 48% | 50c | -1c |
| KXSOL15M | 60-80c | 437 | 67% | 70c | -3c |
| KXSOL15M | 80-100c | 1051 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1122 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 416 | 32% | 29c | +3c |
| KXXRP15M | 40-60c | 391 | 50% | 49c | +1c |
| KXXRP15M | 60-80c | 404 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1082 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1113 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 448 | 29% | 29c | -1c |
| KXZEC15M | 40-60c | 385 | 50% | 50c | +0c |
| KXZEC15M | 60-80c | 414 | 64% | 71c | -6c |
| KXZEC15M | 80-100c | 1054 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1286 | -9c (328) | +2c (374) | -10c / +4c | -8c / -1c |
| KXDOGE15M | 1304 | -5c (356) | +2c (424) | -4c / -1c | -6c / +4c |
| KXETH15M | 1316 | -4c (320) | +3c (358) | -7c / +0c | -1c / +7c |
| KXHYPE15M | 1239 | -7c (392) | -1c (412) | -6c / -0c | -7c / -2c |
| KXNEAR15M | 1266 | -5c (430) | +0c (421) | -5c / +0c | -6c / +0c |
| KXSOL15M | 1267 | -7c (349) | -1c (384) | -4c / -1c | -10c / -2c |
| KXXRP15M | 1224 | -2c (355) | -0c (407) | -2c / +4c | -2c / -4c |
| KXZEC15M | 1255 | -6c (381) | -0c (431) | -5c / -1c | -8c / -0c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
