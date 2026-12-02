# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-02 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1593215.16 | 0.5400 / 0.5500 | 59602.17 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 12552.19 | 0.1600 / 0.1800 | 564.25 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 0.00 | 0.0000 / 0.0700 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 14424.32 | 0.0440 / 0.0500 | 0.058967 | CF Benchmarks |
| KXETH15M | ETH 15 min | 61770.13 | 0.1400 / 0.1500 | 1666.34 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 10140.67 | 0.4400 / 0.4500 | 66.3027 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 10056.05 | 0.4700 / 0.4900 | 3.069 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 32655.21 | 0.1300 / 0.1400 | 72.3165 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 33308.99 | 0.1500 / 0.1600 | 0.9382 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 11919.35 | 0.3400 / 0.3500 | 797.4775 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 2, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 2, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3756 | 39.5 | 48% | 78% (3624) | 82% (3660) | 87% (3690) | 91% (3717) | 0.129 | 0.093 | 1593215.16 |
| KXBNB15M | 3755 | 39.5 | 49% | 79% (3645) | 84% (3668) | 89% (3701) | 92% (3721) | 0.120 | 0.083 | 12552.19 |
| KXDOGE15M | 3755 | 39.5 | 49% | 78% (3663) | 83% (3669) | 89% (3694) | 92% (3724) | 0.120 | 0.083 | 14424.32 |
| KXETH15M | 3754 | 39.5 | 49% | 79% (3651) | 83% (3666) | 89% (3711) | 92% (3720) | 0.124 | 0.084 | 61770.13 |
| KXHYPE15M | 3704 | 39.0 | 48% | 79% (3583) | 84% (3618) | 88% (3652) | 92% (3667) | 0.122 | 0.083 | 10140.67 |
| KXNEAR15M | 3704 | 39.0 | 47% | 80% (3610) | 83% (3643) | 88% (3666) | 92% (3670) | 0.122 | 0.084 | 10056.05 |
| KXSOL15M | 3703 | 39.0 | 48% | 79% (3585) | 83% (3635) | 88% (3667) | 91% (3664) | 0.121 | 0.086 | 32655.21 |
| KXXRP15M | 3703 | 39.0 | 50% | 78% (3614) | 83% (3609) | 88% (3655) | 92% (3672) | 0.123 | 0.087 | 33308.99 |
| KXZEC15M | 3702 | 39.0 | 48% | 80% (3606) | 82% (3631) | 88% (3659) | 92% (3669) | 0.124 | 0.083 | 11919.35 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1786) | 49% (1964) | 46% / 49% | 47% / 48% |
| KXBNB15M | 49% (1825) | 48% (1924) | 50% / 48% | 49% / 48% |
| KXDOGE15M | 48% (1835) | 50% (1914) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (1827) | 51% (1921) | 45% / 52% | 48% / 50% |
| KXHYPE15M | 48% (1791) | 49% (1907) | 48% / 48% | 48% / 50% |
| KXNEAR15M | 46% (1751) | 48% (1947) | 45% / 48% | 47% / 49% |
| KXSOL15M | 48% (1789) | 49% (1908) | 45% / 51% | 50% / 48% |
| KXXRP15M | 48% (1833) | 51% (1864) | 47% / 53% | 50% / 49% |
| KXZEC15M | 46% (1780) | 50% (1916) | 47% / 50% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1170 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 569 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 475 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 477 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 1065 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1233 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 496 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 424 | 50% | 50c | -1c |
| KXBNB15M | 60-80c | 462 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1140 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1197 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 494 | 29% | 30c | -0c |
| KXDOGE15M | 40-60c | 424 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 496 | 67% | 70c | -3c |
| KXDOGE15M | 80-100c | 1144 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1226 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 506 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 418 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 498 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1106 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1219 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 474 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 419 | 49% | 50c | -1c |
| KXHYPE15M | 60-80c | 440 | 69% | 70c | -1c |
| KXHYPE15M | 80-100c | 1152 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1229 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 515 | 31% | 29c | +1c |
| KXNEAR15M | 40-60c | 394 | 45% | 50c | -5c |
| KXNEAR15M | 60-80c | 447 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1119 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1201 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 501 | 28% | 29c | -1c |
| KXSOL15M | 40-60c | 391 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 481 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1129 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1208 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 462 | 34% | 29c | +4c |
| KXXRP15M | 40-60c | 425 | 50% | 49c | +1c |
| KXXRP15M | 60-80c | 443 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1165 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1212 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 491 | 29% | 29c | -1c |
| KXZEC15M | 40-60c | 411 | 52% | 50c | +1c |
| KXZEC15M | 60-80c | 449 | 65% | 71c | -6c |
| KXZEC15M | 80-100c | 1139 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1391 | -8c (353) | +2c (401) | -10c / +4c | -6c / +0c |
| KXDOGE15M | 1424 | -6c (391) | +2c (462) | -5c / +0c | -6c / +4c |
| KXETH15M | 1423 | -4c (344) | +3c (383) | -6c / +0c | -1c / +7c |
| KXHYPE15M | 1349 | -5c (428) | -1c (444) | -5c / -0c | -5c / -2c |
| KXNEAR15M | 1368 | -5c (454) | +0c (455) | -5c / +2c | -4c / -1c |
| KXSOL15M | 1383 | -5c (381) | -2c (415) | -5c / +0c | -6c / -4c |
| KXXRP15M | 1343 | -2c (385) | +1c (445) | -2c / +4c | -2c / -3c |
| KXZEC15M | 1360 | -5c (415) | -0c (464) | -4c / -2c | -6c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
