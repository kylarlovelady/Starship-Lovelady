# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-03 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1479043.08 | 0.0350 / 0.0360 | 53457.33 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 11328.15 | 0.0200 / 0.0220 | 517.21 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 5.00 | 0.0000 / 0.0600 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 18140.11 | 0.1600 / 0.1700 | 0.054379 | CF Benchmarks |
| KXETH15M | ETH 15 min | 63394.48 | 0.1900 / 0.2100 | 1530.84 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 7916.61 | 0.1000 / 0.1100 | 60.5444 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 19046.05 | 0.9100 / 0.9150 | 3.0887 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 19141.88 | 0.0370 / 0.0390 | 65.4182 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 25626.83 | 0.0120 / 0.0140 | 0.8869 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 5943.06 | 0.1200 / 0.1400 | 719.6113 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 3, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 3, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3844 | 40.5 | 48% | 78% (3709) | 82% (3746) | 87% (3777) | 91% (3804) | 0.130 | 0.093 | 1479043.08 |
| KXBNB15M | 3843 | 40.5 | 49% | 79% (3732) | 83% (3755) | 89% (3789) | 92% (3809) | 0.120 | 0.082 | 11328.15 |
| KXDOGE15M | 3843 | 40.5 | 49% | 78% (3746) | 83% (3757) | 89% (3781) | 92% (3812) | 0.120 | 0.083 | 18140.11 |
| KXETH15M | 3842 | 40.5 | 49% | 79% (3738) | 83% (3750) | 89% (3797) | 92% (3807) | 0.124 | 0.084 | 63394.48 |
| KXHYPE15M | 3792 | 40.0 | 48% | 79% (3670) | 84% (3705) | 89% (3738) | 92% (3754) | 0.122 | 0.083 | 7916.61 |
| KXNEAR15M | 3792 | 40.0 | 47% | 80% (3696) | 83% (3730) | 88% (3753) | 92% (3758) | 0.122 | 0.083 | 19046.05 |
| KXSOL15M | 3791 | 40.0 | 48% | 79% (3671) | 83% (3722) | 88% (3754) | 91% (3751) | 0.121 | 0.086 | 19141.88 |
| KXXRP15M | 3791 | 40.0 | 50% | 78% (3699) | 83% (3695) | 88% (3742) | 92% (3759) | 0.123 | 0.087 | 25626.83 |
| KXZEC15M | 3790 | 40.0 | 48% | 80% (3690) | 83% (3719) | 88% (3746) | 92% (3757) | 0.124 | 0.083 | 5943.06 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1826) | 49% (2011) | 45% / 49% | 48% / 48% |
| KXBNB15M | 49% (1866) | 48% (1970) | 50% / 48% | 49% / 47% |
| KXDOGE15M | 48% (1873) | 50% (1963) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (1865) | 50% (1970) | 44% / 52% | 49% / 49% |
| KXHYPE15M | 48% (1832) | 49% (1953) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (1793) | 48% (1992) | 46% / 48% | 47% / 48% |
| KXSOL15M | 48% (1822) | 49% (1962) | 45% / 51% | 50% / 47% |
| KXXRP15M | 48% (1872) | 51% (1912) | 47% / 53% | 50% / 49% |
| KXZEC15M | 46% (1822) | 50% (1961) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1196 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 585 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 485 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 493 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 1085 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1264 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 509 | 29% | 29c | +0c |
| KXBNB15M | 40-60c | 432 | 50% | 50c | -1c |
| KXBNB15M | 60-80c | 475 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1163 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1224 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 511 | 29% | 29c | -1c |
| KXDOGE15M | 40-60c | 437 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 505 | 67% | 70c | -3c |
| KXDOGE15M | 80-100c | 1166 | 93% | 93c | +1c |
| KXETH15M | 0-20c | 1253 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 519 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 430 | 47% | 50c | -2c |
| KXETH15M | 60-80c | 516 | 68% | 71c | -2c |
| KXETH15M | 80-100c | 1124 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1256 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 480 | 29% | 29c | -0c |
| KXHYPE15M | 40-60c | 432 | 49% | 50c | -1c |
| KXHYPE15M | 60-80c | 446 | 69% | 70c | -1c |
| KXHYPE15M | 80-100c | 1178 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1258 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 526 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 405 | 45% | 50c | -4c |
| KXNEAR15M | 60-80c | 458 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1145 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1232 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 516 | 28% | 29c | -1c |
| KXSOL15M | 40-60c | 398 | 47% | 50c | -3c |
| KXSOL15M | 60-80c | 499 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1146 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1238 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 477 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 437 | 50% | 49c | +0c |
| KXXRP15M | 60-80c | 452 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1187 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1241 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 506 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 419 | 52% | 50c | +1c |
| KXZEC15M | 60-80c | 457 | 65% | 71c | -5c |
| KXZEC15M | 80-100c | 1167 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1425 | -8c (361) | +2c (408) | -9c / +4c | -7c / +0c |
| KXDOGE15M | 1463 | -6c (398) | +2c (472) | -5c / -0c | -6c / +6c |
| KXETH15M | 1466 | -4c (353) | +3c (391) | -6c / +0c | -2c / +7c |
| KXHYPE15M | 1374 | -5c (433) | -1c (452) | -4c / +0c | -6c / -2c |
| KXNEAR15M | 1401 | -5c (463) | +0c (465) | -5c / +1c | -4c / -0c |
| KXSOL15M | 1423 | -6c (392) | -1c (422) | -5c / +1c | -7c / -3c |
| KXXRP15M | 1379 | -2c (394) | +1c (454) | -2c / +4c | -3c / -2c |
| KXZEC15M | 1391 | -5c (424) | +0c (475) | -5c / -1c | -6c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
