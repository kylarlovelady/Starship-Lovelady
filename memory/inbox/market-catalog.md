# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-10 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1094324.90 | 0.4200 / 0.4300 | 47829.91 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 7628.87 | 0.4600 / 0.4700 | 445.17 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 255.20 | 0.2100 / 0.3600 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 9318.93 | 0.1800 / 0.1900 | 0.048109 | CF Benchmarks |
| KXETH15M | ETH 15 min | 39807.66 | 0.7900 / 0.8000 | 1463.54 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 7599.72 | 0.5900 / 0.6000 | 62.4843 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 8275.83 | 0.2800 / 0.2900 | 2.7379 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 43185.92 | 0.6400 / 0.6500 | 59.6913 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 39617.80 | 0.6500 / 0.6600 | 0.7984 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 13342.77 | 0.7000 / 0.7100 | 779.9558 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 10, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 10, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4508 | 47.5 | 48% | 78% (4348) | 81% (4391) | 88% (4433) | 91% (4464) | 0.131 | 0.091 | 1094324.90 |
| KXBNB15M | 4507 | 47.5 | 49% | 80% (4379) | 84% (4400) | 89% (4445) | 92% (4464) | 0.119 | 0.081 | 7628.87 |
| KXDOGE15M | 4507 | 47.5 | 49% | 78% (4391) | 83% (4411) | 89% (4438) | 92% (4470) | 0.121 | 0.084 | 9318.93 |
| KXETH15M | 4506 | 47.5 | 48% | 79% (4382) | 83% (4400) | 89% (4454) | 92% (4464) | 0.122 | 0.082 | 39807.66 |
| KXHYPE15M | 4456 | 47.0 | 49% | 79% (4304) | 84% (4357) | 88% (4395) | 92% (4413) | 0.122 | 0.083 | 7599.72 |
| KXNEAR15M | 4456 | 47.0 | 47% | 79% (4340) | 83% (4380) | 88% (4413) | 92% (4419) | 0.121 | 0.083 | 8275.83 |
| KXSOL15M | 4455 | 47.0 | 48% | 79% (4312) | 83% (4368) | 88% (4412) | 91% (4406) | 0.122 | 0.086 | 43185.92 |
| KXXRP15M | 4455 | 47.0 | 49% | 78% (4341) | 82% (4342) | 88% (4399) | 92% (4418) | 0.124 | 0.086 | 39617.80 |
| KXZEC15M | 4454 | 47.0 | 48% | 80% (4333) | 82% (4373) | 88% (4401) | 92% (4416) | 0.125 | 0.083 | 13342.77 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2144) | 49% (2356) | 46% / 49% | 47% / 48% |
| KXBNB15M | 49% (2185) | 48% (2314) | 49% / 48% | 49% / 48% |
| KXDOGE15M | 48% (2190) | 49% (2309) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2174) | 50% (2324) | 45% / 51% | 48% / 49% |
| KXHYPE15M | 48% (2160) | 49% (2288) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2111) | 49% (2337) | 46% / 48% | 47% / 49% |
| KXSOL15M | 47% (2142) | 49% (2305) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (2174) | 50% (2273) | 48% / 51% | 47% / 50% |
| KXZEC15M | 47% (2141) | 50% (2305) | 47% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1421 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 674 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 563 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 590 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1260 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1490 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 597 | 29% | 29c | +0c |
| KXBNB15M | 40-60c | 514 | 50% | 50c | +0c |
| KXBNB15M | 60-80c | 567 | 70% | 70c | -0c |
| KXBNB15M | 80-100c | 1339 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1447 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 616 | 28% | 29c | -1c |
| KXDOGE15M | 40-60c | 514 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 582 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1348 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1472 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 614 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 502 | 47% | 50c | -3c |
| KXETH15M | 60-80c | 598 | 68% | 71c | -2c |
| KXETH15M | 80-100c | 1320 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1465 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 583 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 503 | 50% | 50c | -0c |
| KXHYPE15M | 60-80c | 533 | 71% | 70c | +0c |
| KXHYPE15M | 80-100c | 1372 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1478 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 613 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 478 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 550 | 66% | 70c | -4c |
| KXNEAR15M | 80-100c | 1337 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1440 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 626 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 482 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 581 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1326 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1453 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 578 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 524 | 48% | 49c | -1c |
| KXXRP15M | 60-80c | 524 | 68% | 71c | -3c |
| KXXRP15M | 80-100c | 1376 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1465 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 609 | 30% | 29c | +1c |
| KXZEC15M | 40-60c | 473 | 51% | 50c | +0c |
| KXZEC15M | 60-80c | 557 | 66% | 71c | -4c |
| KXZEC15M | 80-100c | 1350 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1688 | -6c (431) | +3c (484) | -10c / +3c | -2c / +3c |
| KXDOGE15M | 1722 | -5c (472) | +2c (561) | -4c / -0c | -6c / +5c |
| KXETH15M | 1715 | -4c (408) | +1c (474) | -4c / +2c | -3c / +0c |
| KXHYPE15M | 1635 | -4c (507) | -0c (546) | -4c / -1c | -3c / +0c |
| KXNEAR15M | 1654 | -4c (541) | +1c (569) | -5c / +4c | -2c / -1c |
| KXSOL15M | 1699 | -5c (471) | -0c (520) | -7c / +0c | -3c / -1c |
| KXXRP15M | 1640 | -3c (468) | +1c (545) | -2c / +2c | -4c / -1c |
| KXZEC15M | 1648 | -4c (508) | +0c (576) | -7c / -1c | -1c / +2c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
