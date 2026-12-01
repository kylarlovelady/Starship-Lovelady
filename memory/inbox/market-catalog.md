# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-01 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1276075.40 | 0.9540 / 0.9550 | 61018.95 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 5907.32 | 0.9450 / 0.9500 | 564.32 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 241.96 | 0.5700 / 0.6600 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 13690.29 | 0.7300 / 0.7400 | 0.059041 | CF Benchmarks |
| KXETH15M | ETH 15 min | 49851.57 | 0.8700 / 0.8900 | 1704.59 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 16511.57 | 0.2300 / 0.2400 | 69.7039 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 11010.85 | 0.2100 / 0.2200 | 3.2968 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 24924.41 | 0.9240 / 0.9300 | 73.2608 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 42079.36 | 0.9670 / 0.9680 | 0.957 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 14941.13 | 0.9920 / 0.9930 | 837.9631 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 1, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 1, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 3660 | 38.5 | 48% | 78% (3531) | 82% (3566) | 87% (3594) | 91% (3622) | 0.129 | 0.093 | 1276075.40 |
| KXBNB15M | 3659 | 38.5 | 49% | 79% (3552) | 84% (3573) | 89% (3605) | 92% (3627) | 0.120 | 0.082 | 5907.32 |
| KXDOGE15M | 3659 | 38.5 | 49% | 78% (3572) | 84% (3577) | 89% (3598) | 92% (3629) | 0.119 | 0.084 | 13690.29 |
| KXETH15M | 3658 | 38.5 | 49% | 79% (3557) | 83% (3570) | 89% (3617) | 92% (3626) | 0.123 | 0.085 | 49851.57 |
| KXHYPE15M | 3608 | 38.0 | 49% | 79% (3492) | 84% (3525) | 89% (3559) | 92% (3573) | 0.122 | 0.083 | 16511.57 |
| KXNEAR15M | 3608 | 38.0 | 47% | 79% (3515) | 83% (3548) | 88% (3570) | 92% (3575) | 0.122 | 0.085 | 11010.85 |
| KXSOL15M | 3607 | 38.0 | 48% | 79% (3491) | 83% (3540) | 88% (3571) | 91% (3569) | 0.121 | 0.086 | 24924.41 |
| KXXRP15M | 3607 | 38.0 | 50% | 78% (3520) | 83% (3516) | 88% (3561) | 92% (3577) | 0.123 | 0.087 | 42079.36 |
| KXZEC15M | 3606 | 38.0 | 48% | 80% (3511) | 82% (3537) | 89% (3566) | 92% (3575) | 0.125 | 0.083 | 14941.13 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (1743) | 49% (1911) | 46% / 50% | 47% / 48% |
| KXBNB15M | 50% (1781) | 48% (1872) | 51% / 48% | 49% / 48% |
| KXDOGE15M | 48% (1785) | 49% (1868) | 47% / 50% | 50% / 49% |
| KXETH15M | 47% (1784) | 51% (1868) | 45% / 52% | 49% / 50% |
| KXHYPE15M | 48% (1746) | 49% (1856) | 48% / 48% | 48% / 50% |
| KXNEAR15M | 46% (1707) | 48% (1895) | 45% / 48% | 47% / 49% |
| KXSOL15M | 48% (1741) | 49% (1860) | 45% / 50% | 50% / 48% |
| KXXRP15M | 48% (1786) | 51% (1815) | 47% / 52% | 50% / 50% |
| KXZEC15M | 47% (1740) | 50% (1860) | 47% / 50% | 46% / 50% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1131 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 556 | 27% | 29c | -3c |
| KXBTC15M | 40-60c | 468 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 463 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 1042 | 93% | 93c | -0c |
| KXBNB15M | 0-20c | 1197 | 8% | 7c | +0c |
| KXBNB15M | 20-40c | 481 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 414 | 49% | 50c | -1c |
| KXBNB15M | 60-80c | 455 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1112 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1168 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 482 | 29% | 30c | -1c |
| KXDOGE15M | 40-60c | 411 | 51% | 50c | +1c |
| KXDOGE15M | 60-80c | 477 | 67% | 70c | -4c |
| KXDOGE15M | 80-100c | 1121 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1190 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 493 | 32% | 29c | +3c |
| KXETH15M | 40-60c | 411 | 48% | 50c | -2c |
| KXETH15M | 60-80c | 488 | 69% | 71c | -1c |
| KXETH15M | 80-100c | 1076 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1181 | 8% | 7c | +1c |
| KXHYPE15M | 20-40c | 461 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 402 | 48% | 50c | -1c |
| KXHYPE15M | 60-80c | 434 | 69% | 70c | -1c |
| KXHYPE15M | 80-100c | 1130 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1193 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 499 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 386 | 45% | 50c | -5c |
| KXNEAR15M | 60-80c | 439 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1091 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1167 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 487 | 28% | 29c | -1c |
| KXSOL15M | 40-60c | 382 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 466 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1105 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1175 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 447 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 413 | 50% | 49c | +1c |
| KXXRP15M | 60-80c | 434 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1138 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1175 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 477 | 29% | 29c | -1c |
| KXZEC15M | 40-60c | 403 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 440 | 65% | 71c | -5c |
| KXZEC15M | 80-100c | 1111 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1359 | -9c (346) | +2c (389) | -10c / +4c | -8c / -1c |
| KXDOGE15M | 1380 | -5c (375) | +2c (447) | -5c / -1c | -5c / +4c |
| KXETH15M | 1393 | -4c (339) | +3c (373) | -6c / -0c | -2c / +7c |
| KXHYPE15M | 1313 | -6c (413) | -1c (433) | -5c / -0c | -7c / -2c |
| KXNEAR15M | 1336 | -5c (446) | +0c (441) | -6c / +1c | -4c / +0c |
| KXSOL15M | 1344 | -6c (367) | -2c (402) | -5c / +0c | -7c / -4c |
| KXXRP15M | 1307 | -2c (372) | +0c (432) | -2c / +3c | -1c / -2c |
| KXZEC15M | 1329 | -6c (405) | -0c (450) | -4c / -1c | -7c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
