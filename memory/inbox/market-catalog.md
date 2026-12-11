# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-11 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1137027.15 | 0.1800 / 0.1900 | 46756.79 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 4698.61 | 0.1400 / 0.1600 | 443.16 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 54.39 | 0.0000 / 0.0500 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 12484.18 | 0.0470 / 0.0480 | 0.047422 | CF Benchmarks |
| KXETH15M | ETH 15 min | 36171.58 | 0.1600 / 0.1700 | 1455.54 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 8369.44 | 0.0280 / 0.0290 | 59.1659 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 12567.56 | 0.0900 / 0.0910 | 2.6022 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 31007.01 | 0.0100 / 0.0120 | 57.2988 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 48398.01 | 0.0180 / 0.0200 | 0.7811 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 32895.31 | 0.0630 / 0.0640 | 723.4308 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 11, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 11, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4604 | 48.5 | 48% | 78% (4440) | 81% (4485) | 88% (4528) | 91% (4559) | 0.131 | 0.091 | 1137027.15 |
| KXBNB15M | 4603 | 48.5 | 48% | 79% (4468) | 84% (4493) | 89% (4541) | 92% (4559) | 0.120 | 0.082 | 4698.61 |
| KXDOGE15M | 4603 | 48.5 | 49% | 78% (4485) | 83% (4504) | 89% (4533) | 92% (4565) | 0.120 | 0.083 | 12484.18 |
| KXETH15M | 4602 | 48.5 | 48% | 79% (4471) | 83% (4493) | 89% (4549) | 92% (4559) | 0.122 | 0.083 | 36171.58 |
| KXHYPE15M | 4552 | 48.0 | 48% | 79% (4397) | 84% (4452) | 88% (4490) | 92% (4509) | 0.123 | 0.083 | 8369.44 |
| KXNEAR15M | 4552 | 48.0 | 47% | 79% (4432) | 83% (4474) | 88% (4508) | 92% (4514) | 0.121 | 0.083 | 12567.56 |
| KXSOL15M | 4551 | 48.0 | 48% | 79% (4405) | 83% (4462) | 88% (4506) | 91% (4502) | 0.122 | 0.087 | 31007.01 |
| KXXRP15M | 4551 | 48.0 | 49% | 77% (4432) | 82% (4436) | 88% (4493) | 92% (4514) | 0.125 | 0.087 | 48398.01 |
| KXZEC15M | 4550 | 48.0 | 48% | 80% (4427) | 82% (4465) | 88% (4496) | 92% (4512) | 0.124 | 0.083 | 32895.31 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (2191) | 49% (2405) | 46% / 49% | 47% / 48% |
| KXBNB15M | 49% (2229) | 48% (2366) | 49% / 48% | 49% / 47% |
| KXDOGE15M | 48% (2237) | 49% (2358) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2218) | 50% (2376) | 45% / 51% | 48% / 48% |
| KXHYPE15M | 48% (2201) | 49% (2343) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (2149) | 48% (2395) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2187) | 49% (2356) | 45% / 50% | 49% / 48% |
| KXXRP15M | 47% (2218) | 50% (2325) | 48% / 51% | 47% / 50% |
| KXZEC15M | 47% (2189) | 50% (2353) | 47% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1450 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 689 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 573 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 606 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1286 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1519 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 613 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 521 | 50% | 50c | +0c |
| KXBNB15M | 60-80c | 580 | 70% | 71c | -0c |
| KXBNB15M | 80-100c | 1370 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1478 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 628 | 28% | 29c | -1c |
| KXDOGE15M | 40-60c | 527 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 596 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1374 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1496 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 635 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 513 | 46% | 50c | -4c |
| KXETH15M | 60-80c | 608 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1350 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1495 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 600 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 512 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 548 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1397 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1511 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 624 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 491 | 46% | 50c | -3c |
| KXNEAR15M | 60-80c | 566 | 66% | 70c | -5c |
| KXNEAR15M | 80-100c | 1360 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1474 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 636 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 496 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 595 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1350 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1476 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 597 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 542 | 49% | 50c | -1c |
| KXXRP15M | 60-80c | 538 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1398 | 92% | 93c | -1c |
| KXZEC15M | 0-20c | 1498 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 615 | 30% | 29c | +1c |
| KXZEC15M | 40-60c | 485 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 568 | 66% | 71c | -4c |
| KXZEC15M | 80-100c | 1384 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1725 | -7c (443) | +2c (494) | -10c / +3c | -5c / +2c |
| KXDOGE15M | 1761 | -6c (485) | +2c (572) | -4c / -0c | -7c / +5c |
| KXETH15M | 1757 | -4c (417) | +1c (487) | -3c / +2c | -5c / +0c |
| KXHYPE15M | 1676 | -4c (524) | -0c (559) | -5c / -1c | -3c / -0c |
| KXNEAR15M | 1694 | -4c (558) | +1c (582) | -5c / +2c | -4c / +0c |
| KXSOL15M | 1737 | -5c (484) | +0c (530) | -7c / -0c | -4c / +0c |
| KXXRP15M | 1691 | -3c (485) | +1c (563) | -2c / +1c | -5c / -0c |
| KXZEC15M | 1677 | -4c (517) | +0c (587) | -6c / -0c | -2c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
