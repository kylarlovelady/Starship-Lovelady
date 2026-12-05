# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-05 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 3367040.90 | 0.9180 / 0.9190 | 43947.35 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 47709.55 | 0.7800 / 0.7900 | 437.72 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 27.26 | 0.0000 / 0.1000 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 81246.11 | 0.9170 / 0.9180 | 0.045337 | CF Benchmarks |
| KXETH15M | ETH 15 min | 252148.42 | 0.9790 / 0.9800 | 1395.98 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 44152.45 | 0.7700 / 0.7900 | 57.1562 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 39066.70 | 0.9410 / 0.9470 | 2.7559 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 97116.98 | 0.9520 / 0.9530 | 56.6367 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 118196.40 | 0.9010 / 0.9070 | 0.7519 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 91910.37 | 0.9920 / 0.9960 | 792.0412 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 5, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 5, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4036 | 42.5 | 47% | 78% (3894) | 82% (3936) | 88% (3967) | 91% (3995) | 0.128 | 0.091 | 3367040.90 |
| KXBNB15M | 4035 | 42.5 | 48% | 79% (3919) | 84% (3943) | 89% (3978) | 92% (3999) | 0.119 | 0.081 | 47709.55 |
| KXDOGE15M | 4035 | 42.5 | 48% | 78% (3932) | 83% (3945) | 89% (3969) | 92% (4001) | 0.119 | 0.083 | 81246.11 |
| KXETH15M | 4034 | 42.5 | 48% | 79% (3926) | 83% (3937) | 89% (3988) | 92% (3997) | 0.122 | 0.083 | 252148.42 |
| KXHYPE15M | 3984 | 42.0 | 48% | 79% (3855) | 84% (3893) | 88% (3928) | 92% (3945) | 0.122 | 0.083 | 44152.45 |
| KXNEAR15M | 3984 | 42.0 | 47% | 79% (3885) | 83% (3916) | 88% (3945) | 92% (3949) | 0.122 | 0.084 | 39066.70 |
| KXSOL15M | 3983 | 42.0 | 48% | 79% (3856) | 84% (3909) | 88% (3944) | 91% (3943) | 0.120 | 0.084 | 97116.98 |
| KXXRP15M | 3983 | 42.0 | 49% | 78% (3885) | 83% (3883) | 88% (3930) | 92% (3950) | 0.122 | 0.086 | 118196.40 |
| KXZEC15M | 3982 | 42.0 | 48% | 80% (3875) | 83% (3907) | 89% (3937) | 92% (3948) | 0.124 | 0.082 | 91910.37 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (1902) | 48% (2127) | 46% / 49% | 46% / 47% |
| KXBNB15M | 49% (1946) | 47% (2082) | 50% / 48% | 48% / 47% |
| KXDOGE15M | 48% (1951) | 49% (2077) | 46% / 50% | 49% / 48% |
| KXETH15M | 46% (1944) | 50% (2083) | 45% / 52% | 47% / 49% |
| KXHYPE15M | 48% (1919) | 49% (2058) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (1879) | 48% (2098) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (1901) | 48% (2075) | 45% / 50% | 49% / 47% |
| KXXRP15M | 48% (1948) | 50% (2028) | 47% / 52% | 48% / 49% |
| KXZEC15M | 46% (1914) | 50% (2061) | 47% / 51% | 46% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1278 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 614 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 500 | 50% | 50c | -0c |
| KXBTC15M | 60-80c | 512 | 66% | 70c | -4c |
| KXBTC15M | 80-100c | 1132 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1338 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 535 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 454 | 50% | 50c | -0c |
| KXBNB15M | 60-80c | 502 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1206 | 93% | 93c | +0c |
| KXDOGE15M | 0-20c | 1300 | 6% | 7c | -1c |
| KXDOGE15M | 20-40c | 536 | 29% | 30c | -1c |
| KXDOGE15M | 40-60c | 466 | 50% | 50c | -0c |
| KXDOGE15M | 60-80c | 521 | 67% | 70c | -3c |
| KXDOGE15M | 80-100c | 1212 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1324 | 7% | 7c | +0c |
| KXETH15M | 20-40c | 548 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 450 | 47% | 50c | -2c |
| KXETH15M | 60-80c | 538 | 68% | 71c | -2c |
| KXETH15M | 80-100c | 1174 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1320 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 512 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 452 | 49% | 50c | -1c |
| KXHYPE15M | 60-80c | 469 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1231 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1326 | 7% | 7c | -0c |
| KXNEAR15M | 20-40c | 556 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 428 | 45% | 50c | -5c |
| KXNEAR15M | 60-80c | 476 | 66% | 70c | -5c |
| KXNEAR15M | 80-100c | 1198 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1303 | 7% | 7c | +0c |
| KXSOL15M | 20-40c | 550 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 415 | 48% | 50c | -2c |
| KXSOL15M | 60-80c | 522 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1193 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1315 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 505 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 462 | 49% | 50c | -0c |
| KXXRP15M | 60-80c | 466 | 67% | 71c | -3c |
| KXXRP15M | 80-100c | 1235 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1307 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 536 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 438 | 51% | 50c | +1c |
| KXZEC15M | 60-80c | 480 | 66% | 71c | -5c |
| KXZEC15M | 80-100c | 1221 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1500 | -8c (380) | +2c (441) | -9c / +3c | -6c / +0c |
| KXDOGE15M | 1533 | -6c (417) | +2c (504) | -5c / -1c | -6c / +4c |
| KXETH15M | 1537 | -4c (367) | +2c (426) | -6c / +1c | -2c / +2c |
| KXHYPE15M | 1449 | -4c (451) | -2c (489) | -4c / -1c | -4c / -3c |
| KXNEAR15M | 1472 | -4c (480) | +0c (503) | -5c / +1c | -4c / -1c |
| KXSOL15M | 1497 | -5c (411) | -2c (459) | -5c / -0c | -5c / -4c |
| KXXRP15M | 1446 | -2c (410) | +0c (484) | -2c / +3c | -3c / -2c |
| KXZEC15M | 1463 | -5c (442) | +0c (516) | -6c / -2c | -4c / +2c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
