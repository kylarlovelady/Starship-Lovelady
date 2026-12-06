# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-06 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 2016344.33 | 0.3500 / 0.3600 | 44798.52 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 34253.28 | 0.2700 / 0.2900 | 443.27 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 1.00 | 0.0100 / 0.1100 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 18785.03 | 0.4700 / 0.4900 | 0.046545 | CF Benchmarks |
| KXETH15M | ETH 15 min | 116302.96 | 0.2800 / 0.2900 | 1411.64 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 14718.28 | 0.3900 / 0.4000 | 61.9694 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 20428.99 | 0.4800 / 0.4900 | 2.8888 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 66343.84 | 0.5200 / 0.5300 | 59.864 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 54548.23 | 0.2100 / 0.2200 | 0.7482 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 16976.99 | 0.5200 / 0.5300 | 812.7217 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 6, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 6, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4132 | 43.5 | 47% | 78% (3987) | 82% (4030) | 87% (4063) | 91% (4090) | 0.129 | 0.091 | 2016344.33 |
| KXBNB15M | 4131 | 43.5 | 48% | 80% (4015) | 84% (4038) | 89% (4073) | 92% (4094) | 0.119 | 0.081 | 34253.28 |
| KXDOGE15M | 4131 | 43.5 | 49% | 78% (4025) | 84% (4041) | 89% (4064) | 92% (4096) | 0.119 | 0.084 | 18785.03 |
| KXETH15M | 4130 | 43.5 | 48% | 79% (4020) | 83% (4032) | 89% (4082) | 92% (4093) | 0.122 | 0.083 | 116302.96 |
| KXHYPE15M | 4080 | 43.0 | 48% | 79% (3949) | 84% (3987) | 88% (4022) | 92% (4040) | 0.122 | 0.083 | 14718.28 |
| KXNEAR15M | 4080 | 43.0 | 47% | 79% (3978) | 83% (4009) | 88% (4041) | 92% (4044) | 0.122 | 0.084 | 20428.99 |
| KXSOL15M | 4079 | 43.0 | 48% | 79% (3948) | 84% (4004) | 88% (4040) | 91% (4038) | 0.120 | 0.084 | 66343.84 |
| KXXRP15M | 4079 | 43.0 | 49% | 78% (3979) | 83% (3979) | 88% (4025) | 92% (4045) | 0.122 | 0.086 | 54548.23 |
| KXZEC15M | 4078 | 43.0 | 48% | 80% (3969) | 83% (4001) | 89% (4032) | 92% (4044) | 0.124 | 0.082 | 16976.99 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1956) | 48% (2169) | 46% / 49% | 47% / 48% |
| KXBNB15M | 49% (1997) | 47% (2127) | 50% / 47% | 49% / 47% |
| KXDOGE15M | 48% (2006) | 49% (2118) | 46% / 50% | 50% / 49% |
| KXETH15M | 46% (1997) | 50% (2126) | 45% / 52% | 48% / 49% |
| KXHYPE15M | 48% (1972) | 49% (2101) | 47% / 48% | 49% / 49% |
| KXNEAR15M | 46% (1928) | 48% (2145) | 46% / 47% | 46% / 49% |
| KXSOL15M | 48% (1955) | 49% (2117) | 45% / 50% | 50% / 47% |
| KXXRP15M | 48% (1992) | 50% (2080) | 47% / 51% | 48% / 49% |
| KXZEC15M | 46% (1956) | 50% (2115) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1312 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 627 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 509 | 50% | 50c | -0c |
| KXBTC15M | 60-80c | 523 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1161 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1368 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 552 | 29% | 29c | +0c |
| KXBNB15M | 40-60c | 462 | 50% | 50c | -0c |
| KXBNB15M | 60-80c | 512 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1237 | 93% | 93c | +0c |
| KXDOGE15M | 0-20c | 1337 | 7% | 7c | -1c |
| KXDOGE15M | 20-40c | 542 | 29% | 29c | -1c |
| KXDOGE15M | 40-60c | 473 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 532 | 68% | 70c | -3c |
| KXDOGE15M | 80-100c | 1247 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1356 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 560 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 458 | 47% | 50c | -3c |
| KXETH15M | 60-80c | 551 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1205 | 94% | 93c | +0c |
| KXHYPE15M | 0-20c | 1348 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 523 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 463 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 485 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1261 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1358 | 7% | 7c | -0c |
| KXNEAR15M | 20-40c | 570 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 438 | 45% | 50c | -5c |
| KXNEAR15M | 60-80c | 488 | 66% | 70c | -4c |
| KXNEAR15M | 80-100c | 1226 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1333 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 559 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 429 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 537 | 68% | 71c | -2c |
| KXSOL15M | 80-100c | 1221 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1348 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 518 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 471 | 49% | 50c | -0c |
| KXXRP15M | 60-80c | 479 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1263 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1340 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 550 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 446 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 495 | 66% | 71c | -5c |
| KXZEC15M | 80-100c | 1247 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1536 | -7c (387) | +2c (455) | -9c / +3c | -5c / +0c |
| KXDOGE15M | 1557 | -6c (421) | +2c (515) | -6c / -1c | -5c / +5c |
| KXETH15M | 1570 | -4c (372) | +2c (439) | -6c / +1c | -1c / +3c |
| KXHYPE15M | 1487 | -4c (460) | -1c (506) | -4c / -1c | -4c / -1c |
| KXNEAR15M | 1509 | -4c (492) | +1c (519) | -6c / +2c | -2c / -0c |
| KXSOL15M | 1535 | -4c (421) | -2c (474) | -6c / -1c | -3c / -2c |
| KXXRP15M | 1481 | -3c (420) | +0c (498) | -2c / +3c | -3c / -2c |
| KXZEC15M | 1500 | -5c (451) | +0c (533) | -6c / -1c | -4c / +2c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
