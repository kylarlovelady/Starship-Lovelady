# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-08 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 965255.43 | 0.4100 / 0.4200 | 47520.85 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 3211.82 | 0.5700 / 0.5800 | 448.95 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 453.39 | 0.3000 / 0.3200 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 9191.89 | 0.4800 / 0.4900 | 0.048914 | CF Benchmarks |
| KXETH15M | ETH 15 min | 34501.94 | 0.5100 / 0.5200 | 1444.39 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 11513.53 | 0.8700 / 0.8800 | 59.4334 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 9693.70 | 0.5100 / 0.5300 | 2.9898 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 48020.18 | 0.2900 / 0.3000 | 59.8673 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 29985.69 | 0.8100 / 0.8200 | 0.7925 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 10364.86 | 0.7500 / 0.7700 | 759.9201 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 8, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 8, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4324 | 45.5 | 48% | 78% (4174) | 82% (4213) | 88% (4253) | 91% (4282) | 0.130 | 0.091 | 965255.43 |
| KXBNB15M | 4323 | 45.5 | 48% | 80% (4203) | 83% (4223) | 89% (4263) | 92% (4285) | 0.120 | 0.081 | 3211.82 |
| KXDOGE15M | 4323 | 45.5 | 49% | 78% (4214) | 83% (4231) | 89% (4255) | 92% (4287) | 0.120 | 0.084 | 9191.89 |
| KXETH15M | 4322 | 45.5 | 48% | 79% (4205) | 83% (4220) | 89% (4272) | 92% (4284) | 0.122 | 0.082 | 34501.94 |
| KXHYPE15M | 4272 | 45.0 | 49% | 79% (4127) | 84% (4177) | 88% (4214) | 92% (4231) | 0.122 | 0.083 | 11513.53 |
| KXNEAR15M | 4272 | 45.0 | 47% | 79% (4164) | 83% (4197) | 88% (4230) | 92% (4236) | 0.122 | 0.083 | 9693.70 |
| KXSOL15M | 4271 | 45.0 | 48% | 79% (4135) | 84% (4189) | 88% (4231) | 91% (4225) | 0.121 | 0.085 | 48020.18 |
| KXXRP15M | 4271 | 45.0 | 49% | 78% (4167) | 83% (4165) | 88% (4217) | 92% (4235) | 0.122 | 0.086 | 29985.69 |
| KXZEC15M | 4270 | 45.0 | 48% | 80% (4153) | 82% (4191) | 88% (4221) | 92% (4233) | 0.125 | 0.083 | 10364.86 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (2056) | 49% (2261) | 46% / 49% | 47% / 49% |
| KXBNB15M | 49% (2088) | 48% (2228) | 50% / 48% | 48% / 48% |
| KXDOGE15M | 48% (2107) | 50% (2209) | 46% / 50% | 50% / 49% |
| KXETH15M | 46% (2087) | 50% (2228) | 45% / 51% | 48% / 49% |
| KXHYPE15M | 48% (2071) | 49% (2194) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2024) | 49% (2241) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2049) | 49% (2215) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (2089) | 50% (2175) | 48% / 51% | 48% / 50% |
| KXZEC15M | 46% (2051) | 50% (2212) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1373 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 649 | 28% | 29c | -2c |
| KXBTC15M | 40-60c | 535 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 557 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1210 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1436 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 575 | 30% | 29c | +1c |
| KXBNB15M | 40-60c | 490 | 50% | 50c | +0c |
| KXBNB15M | 60-80c | 538 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1284 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1396 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 581 | 29% | 29c | -1c |
| KXDOGE15M | 40-60c | 491 | 51% | 50c | +1c |
| KXDOGE15M | 60-80c | 560 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1295 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1420 | 7% | 7c | +0c |
| KXETH15M | 20-40c | 589 | 32% | 29c | +2c |
| KXETH15M | 40-60c | 482 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 572 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1259 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1418 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 555 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 481 | 51% | 50c | +1c |
| KXHYPE15M | 60-80c | 508 | 71% | 70c | +0c |
| KXHYPE15M | 80-100c | 1310 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1420 | 7% | 7c | -0c |
| KXNEAR15M | 20-40c | 590 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 458 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 521 | 66% | 70c | -4c |
| KXNEAR15M | 80-100c | 1283 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1391 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 593 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 460 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 556 | 69% | 70c | -2c |
| KXSOL15M | 80-100c | 1271 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1411 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 542 | 34% | 29c | +4c |
| KXXRP15M | 40-60c | 498 | 49% | 50c | -1c |
| KXXRP15M | 60-80c | 506 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1314 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1409 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 580 | 30% | 29c | +1c |
| KXZEC15M | 40-60c | 461 | 51% | 50c | +0c |
| KXZEC15M | 60-80c | 524 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1296 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1613 | -7c (410) | +2c (469) | -10c / +3c | -3c / +2c |
| KXDOGE15M | 1642 | -5c (447) | +2c (539) | -5c / -0c | -5c / +5c |
| KXETH15M | 1644 | -4c (391) | +1c (456) | -5c / +1c | -2c / +2c |
| KXHYPE15M | 1560 | -4c (486) | -1c (521) | -4c / -1c | -3c / +0c |
| KXNEAR15M | 1582 | -4c (519) | +1c (545) | -5c / +3c | -3c / -0c |
| KXSOL15M | 1619 | -5c (448) | -1c (499) | -7c / +1c | -2c / -2c |
| KXXRP15M | 1560 | -2c (447) | +1c (519) | -3c / +3c | -2c / -1c |
| KXZEC15M | 1574 | -4c (480) | +1c (555) | -6c / -1c | -2c / +3c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
