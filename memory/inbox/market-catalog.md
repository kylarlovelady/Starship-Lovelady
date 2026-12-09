# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-09 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1203702.84 | 0.8400 / 0.8500 | 48655.12 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 2234.48 | 0.4100 / 0.4200 | 450.97 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 43.93 | 0.0000 / 0.0600 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 9217.92 | 0.3400 / 0.3500 | 0.048907 | CF Benchmarks |
| KXETH15M | ETH 15 min | 45117.71 | 0.6500 / 0.6600 | 1446.75 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 8667.36 | 0.3100 / 0.3300 | 60.8193 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 3744.62 | 0.3000 / 0.3100 | 2.8159 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 39008.66 | 0.1700 / 0.1800 | 60.6247 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 29279.35 | 0.3900 / 0.4000 | 0.802 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 10774.43 | 0.9630 / 0.9700 | 765.0435 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 9, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 9, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4420 | 46.5 | 48% | 78% (4260) | 82% (4304) | 88% (4346) | 91% (4377) | 0.130 | 0.091 | 1203702.84 |
| KXBNB15M | 4419 | 46.5 | 48% | 79% (4295) | 83% (4317) | 89% (4358) | 92% (4378) | 0.120 | 0.081 | 2234.48 |
| KXDOGE15M | 4419 | 46.5 | 49% | 78% (4309) | 83% (4325) | 89% (4351) | 92% (4382) | 0.120 | 0.083 | 9217.92 |
| KXETH15M | 4418 | 46.5 | 48% | 79% (4297) | 83% (4313) | 89% (4367) | 92% (4377) | 0.122 | 0.082 | 45117.71 |
| KXHYPE15M | 4368 | 46.0 | 49% | 79% (4219) | 84% (4272) | 88% (4308) | 92% (4327) | 0.123 | 0.083 | 8667.36 |
| KXNEAR15M | 4368 | 46.0 | 47% | 79% (4259) | 83% (4292) | 88% (4325) | 92% (4331) | 0.122 | 0.083 | 3744.62 |
| KXSOL15M | 4367 | 46.0 | 48% | 79% (4226) | 83% (4284) | 88% (4324) | 91% (4318) | 0.121 | 0.085 | 39008.66 |
| KXXRP15M | 4367 | 46.0 | 49% | 78% (4260) | 83% (4260) | 88% (4312) | 92% (4330) | 0.124 | 0.087 | 29279.35 |
| KXZEC15M | 4366 | 46.0 | 48% | 80% (4246) | 82% (4285) | 88% (4314) | 92% (4328) | 0.125 | 0.083 | 10774.43 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2103) | 49% (2310) | 46% / 49% | 47% / 49% |
| KXBNB15M | 49% (2137) | 48% (2275) | 50% / 48% | 49% / 48% |
| KXDOGE15M | 48% (2154) | 50% (2258) | 46% / 50% | 50% / 49% |
| KXETH15M | 46% (2129) | 50% (2282) | 45% / 51% | 47% / 49% |
| KXHYPE15M | 48% (2119) | 49% (2242) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2067) | 48% (2294) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2097) | 49% (2263) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (2132) | 50% (2228) | 48% / 51% | 48% / 50% |
| KXZEC15M | 47% (2098) | 50% (2261) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1399 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 666 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 551 | 50% | 50c | +1c |
| KXBTC15M | 60-80c | 570 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1234 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1465 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 589 | 30% | 29c | +0c |
| KXBNB15M | 40-60c | 499 | 50% | 50c | +0c |
| KXBNB15M | 60-80c | 554 | 70% | 70c | -0c |
| KXBNB15M | 80-100c | 1312 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1425 | 7% | 7c | +0c |
| KXDOGE15M | 20-40c | 599 | 29% | 29c | -1c |
| KXDOGE15M | 40-60c | 503 | 50% | 50c | +1c |
| KXDOGE15M | 60-80c | 569 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1323 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1450 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 603 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 495 | 47% | 50c | -3c |
| KXETH15M | 60-80c | 582 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1288 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1441 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 573 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 491 | 50% | 50c | +1c |
| KXHYPE15M | 60-80c | 522 | 70% | 70c | +0c |
| KXHYPE15M | 80-100c | 1341 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1451 | 7% | 7c | -1c |
| KXNEAR15M | 20-40c | 603 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 468 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 536 | 66% | 70c | -4c |
| KXNEAR15M | 80-100c | 1310 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1417 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 609 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 471 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 570 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1300 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1432 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 565 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 509 | 49% | 49c | -1c |
| KXXRP15M | 60-80c | 515 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1346 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1438 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 594 | 30% | 29c | +1c |
| KXZEC15M | 40-60c | 471 | 51% | 50c | +0c |
| KXZEC15M | 60-80c | 539 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1324 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1652 | -6c (421) | +2c (478) | -10c / +3c | -3c / +1c |
| KXDOGE15M | 1681 | -5c (456) | +2c (550) | -5c / +0c | -4c / +4c |
| KXETH15M | 1681 | -4c (399) | +1c (466) | -5c / +2c | -2c / +0c |
| KXHYPE15M | 1602 | -4c (497) | -0c (536) | -4c / -1c | -3c / +1c |
| KXNEAR15M | 1620 | -4c (533) | +1c (557) | -5c / +2c | -3c / -0c |
| KXSOL15M | 1660 | -5c (459) | -1c (512) | -6c / +0c | -3c / -2c |
| KXXRP15M | 1603 | -3c (456) | +1c (532) | -3c / +3c | -2c / -1c |
| KXZEC15M | 1613 | -4c (497) | +1c (568) | -7c / -1c | -2c / +2c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
