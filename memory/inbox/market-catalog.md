# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-07 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 2039901.40 | 0.0180 / 0.0190 | 47874.31 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 16699.24 | 0.0100 / 0.0120 | 461.94 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 3.00 | 0.2800 / 0.3500 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 34976.27 | 0.3500 / 0.3600 | 0.050281 | CF Benchmarks |
| KXETH15M | ETH 15 min | 99608.94 | 0.0230 / 0.0240 | 1492.58 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 15178.27 | 0.0410 / 0.0500 | 61.4926 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 26624.10 | 0.0490 / 0.0530 | 2.8495 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 60448.71 | 0.0190 / 0.0230 | 62.4193 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 58723.24 | 0.0450 / 0.0460 | 0.8092 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 23083.49 | 0.0050 / 0.0060 | 823.734 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 7, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 7, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4228 | 44.5 | 48% | 78% (4080) | 82% (4123) | 88% (4158) | 91% (4186) | 0.129 | 0.091 | 2039901.40 |
| KXBNB15M | 4227 | 44.5 | 48% | 79% (4110) | 84% (4131) | 89% (4168) | 92% (4190) | 0.119 | 0.081 | 16699.24 |
| KXDOGE15M | 4227 | 44.5 | 49% | 78% (4119) | 84% (4135) | 89% (4160) | 92% (4191) | 0.120 | 0.084 | 34976.27 |
| KXETH15M | 4226 | 44.5 | 48% | 79% (4113) | 83% (4127) | 89% (4176) | 92% (4188) | 0.122 | 0.082 | 99608.94 |
| KXHYPE15M | 4176 | 44.0 | 49% | 79% (4036) | 84% (4081) | 88% (4118) | 92% (4136) | 0.122 | 0.083 | 15178.27 |
| KXNEAR15M | 4176 | 44.0 | 47% | 79% (4069) | 83% (4104) | 88% (4136) | 92% (4140) | 0.122 | 0.083 | 26624.10 |
| KXSOL15M | 4175 | 44.0 | 48% | 79% (4041) | 84% (4097) | 88% (4135) | 91% (4130) | 0.120 | 0.085 | 60448.71 |
| KXXRP15M | 4175 | 44.0 | 49% | 78% (4073) | 83% (4073) | 88% (4121) | 92% (4140) | 0.121 | 0.086 | 58723.24 |
| KXZEC15M | 4174 | 44.0 | 48% | 80% (4059) | 83% (4096) | 88% (4127) | 92% (4140) | 0.124 | 0.083 | 23083.49 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2010) | 49% (2211) | 46% / 49% | 47% / 48% |
| KXBNB15M | 49% (2044) | 47% (2176) | 50% / 47% | 48% / 48% |
| KXDOGE15M | 48% (2062) | 50% (2158) | 46% / 50% | 50% / 49% |
| KXETH15M | 46% (2042) | 50% (2177) | 45% / 51% | 48% / 49% |
| KXHYPE15M | 48% (2022) | 49% (2147) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (1978) | 48% (2191) | 46% / 48% | 47% / 49% |
| KXSOL15M | 48% (2007) | 49% (2161) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (2042) | 50% (2126) | 48% / 51% | 48% / 50% |
| KXZEC15M | 46% (2003) | 50% (2164) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1340 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 638 | 28% | 29c | -2c |
| KXBTC15M | 40-60c | 520 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 540 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1190 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1397 | 7% | 7c | -0c |
| KXBNB15M | 20-40c | 567 | 30% | 29c | +0c |
| KXBNB15M | 40-60c | 473 | 50% | 50c | -0c |
| KXBNB15M | 60-80c | 525 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1265 | 93% | 93c | +0c |
| KXDOGE15M | 0-20c | 1366 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 558 | 28% | 29c | -1c |
| KXDOGE15M | 40-60c | 482 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 545 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1276 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1387 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 576 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 466 | 47% | 50c | -2c |
| KXETH15M | 60-80c | 561 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1236 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1386 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 536 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 471 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 494 | 70% | 70c | +0c |
| KXHYPE15M | 80-100c | 1289 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1389 | 7% | 7c | -0c |
| KXNEAR15M | 20-40c | 581 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 449 | 45% | 50c | -4c |
| KXNEAR15M | 60-80c | 506 | 66% | 70c | -4c |
| KXNEAR15M | 80-100c | 1251 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1362 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 573 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 444 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 547 | 69% | 71c | -2c |
| KXSOL15M | 80-100c | 1249 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1380 | 7% | 7c | -0c |
| KXXRP15M | 20-40c | 525 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 483 | 49% | 50c | -1c |
| KXXRP15M | 60-80c | 493 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1294 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1375 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 564 | 29% | 29c | +0c |
| KXZEC15M | 40-60c | 454 | 51% | 50c | +0c |
| KXZEC15M | 60-80c | 505 | 66% | 71c | -5c |
| KXZEC15M | 80-100c | 1276 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1575 | -7c (400) | +2c (461) | -10c / +3c | -4c / +1c |
| KXDOGE15M | 1595 | -5c (435) | +2c (526) | -5c / -0c | -5c / +5c |
| KXETH15M | 1604 | -4c (384) | +1c (446) | -6c / +1c | -1c / +1c |
| KXHYPE15M | 1517 | -4c (472) | -1c (510) | -4c / -1c | -4c / -1c |
| KXNEAR15M | 1549 | -4c (508) | +1c (533) | -5c / +3c | -2c / -0c |
| KXSOL15M | 1574 | -5c (434) | -1c (486) | -6c / +0c | -3c / -3c |
| KXXRP15M | 1514 | -2c (434) | +0c (504) | -2c / +2c | -2c / -2c |
| KXZEC15M | 1532 | -5c (466) | -0c (543) | -7c / -1c | -3c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
