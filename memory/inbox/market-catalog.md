# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-19 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1567163.47 | 0.9870 / 0.9880 | 46874.89 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 26079.44 | 0.9850 / 0.9860 | 454.64 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 177.06 | 0.0600 / 0.0800 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 46129.40 | 0.8000 / 0.8100 | 0.050229 | CF Benchmarks |
| KXETH15M | ETH 15 min | 60616.45 | 0.9750 / 0.9760 | 1561.08 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 40533.98 | 0.7600 / 0.7700 | 66.2643 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 25291.37 | 0.9730 / 0.9740 | 2.4121 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 31908.00 | 0.9680 / 0.9690 | 59.847 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 35978.38 | 0.9170 / 0.9180 | 0.7943 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 48770.79 | 0.7000 / 0.7100 | 676.3054 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 19, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 19, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 5364 | 56.5 | 48% | 78% (5181) | 82% (5230) | 88% (5278) | 91% (5306) | 0.129 | 0.092 | 1567163.47 |
| KXBNB15M | 5363 | 56.5 | 49% | 79% (5204) | 84% (5239) | 89% (5294) | 91% (5310) | 0.120 | 0.082 | 26079.44 |
| KXDOGE15M | 5363 | 56.5 | 49% | 78% (5223) | 83% (5253) | 88% (5284) | 92% (5311) | 0.122 | 0.087 | 46129.40 |
| KXETH15M | 5362 | 56.5 | 49% | 79% (5205) | 83% (5241) | 89% (5304) | 92% (5310) | 0.121 | 0.084 | 60616.45 |
| KXHYPE15M | 5312 | 56.0 | 49% | 79% (5131) | 84% (5193) | 88% (5239) | 92% (5259) | 0.122 | 0.084 | 40533.98 |
| KXNEAR15M | 5312 | 56.0 | 47% | 79% (5168) | 83% (5210) | 88% (5254) | 91% (5267) | 0.124 | 0.086 | 25291.37 |
| KXSOL15M | 5312 | 56.0 | 48% | 79% (5137) | 83% (5206) | 88% (5250) | 90% (5254) | 0.123 | 0.088 | 31908.00 |
| KXXRP15M | 5312 | 56.0 | 49% | 78% (5171) | 83% (5181) | 88% (5242) | 92% (5262) | 0.123 | 0.086 | 35978.38 |
| KXZEC15M | 5311 | 56.0 | 48% | 80% (5164) | 83% (5209) | 89% (5249) | 92% (5268) | 0.123 | 0.082 | 48770.79 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2562) | 49% (2793) | 45% / 48% | 48% / 49% |
| KXBNB15M | 49% (2606) | 48% (2748) | 48% / 48% | 50% / 48% |
| KXDOGE15M | 48% (2617) | 50% (2737) | 46% / 50% | 50% / 50% |
| KXETH15M | 47% (2611) | 50% (2742) | 45% / 51% | 49% / 49% |
| KXHYPE15M | 49% (2593) | 49% (2710) | 47% / 49% | 50% / 50% |
| KXNEAR15M | 46% (2510) | 48% (2793) | 45% / 48% | 47% / 49% |
| KXSOL15M | 47% (2561) | 49% (2742) | 46% / 49% | 49% / 49% |
| KXXRP15M | 48% (2610) | 51% (2693) | 47% / 51% | 48% / 51% |
| KXZEC15M | 47% (2553) | 50% (2749) | 46% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1670 | 8% | 8c | +1c |
| KXBTC15M | 20-40c | 813 | 28% | 29c | -2c |
| KXBTC15M | 40-60c | 652 | 50% | 50c | -0c |
| KXBTC15M | 60-80c | 721 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1508 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1739 | 7% | 7c | -0c |
| KXBNB15M | 20-40c | 723 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 601 | 51% | 50c | +1c |
| KXBNB15M | 60-80c | 680 | 69% | 70c | -2c |
| KXBNB15M | 80-100c | 1620 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1680 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 747 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 603 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 728 | 69% | 70c | -2c |
| KXDOGE15M | 80-100c | 1605 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1718 | 7% | 7c | -0c |
| KXETH15M | 20-40c | 744 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 596 | 46% | 50c | -3c |
| KXETH15M | 60-80c | 706 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1598 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1716 | 8% | 7c | +0c |
| KXHYPE15M | 20-40c | 706 | 29% | 29c | -1c |
| KXHYPE15M | 40-60c | 611 | 50% | 50c | +1c |
| KXHYPE15M | 60-80c | 653 | 70% | 70c | -0c |
| KXHYPE15M | 80-100c | 1626 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1741 | 7% | 8c | -0c |
| KXNEAR15M | 20-40c | 743 | 31% | 29c | +2c |
| KXNEAR15M | 40-60c | 584 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 683 | 65% | 70c | -6c |
| KXNEAR15M | 80-100c | 1561 | 93% | 93c | +0c |
| KXSOL15M | 0-20c | 1692 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 741 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 604 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 705 | 68% | 70c | -2c |
| KXSOL15M | 80-100c | 1570 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1698 | 7% | 7c | +0c |
| KXXRP15M | 20-40c | 692 | 32% | 29c | +3c |
| KXXRP15M | 40-60c | 640 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 637 | 67% | 71c | -3c |
| KXXRP15M | 80-100c | 1645 | 93% | 93c | +0c |
| KXZEC15M | 0-20c | 1726 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 734 | 29% | 29c | -0c |
| KXZEC15M | 40-60c | 578 | 49% | 50c | -1c |
| KXZEC15M | 60-80c | 672 | 67% | 71c | -3c |
| KXZEC15M | 80-100c | 1601 | 93% | 93c | -0c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 2015 | -6c (512) | +2c (583) | -9c / +3c | -3c / +1c |
| KXDOGE15M | 2088 | -5c (583) | +2c (686) | -5c / +2c | -5c / +2c |
| KXETH15M | 2047 | -4c (490) | +0c (578) | -5c / +2c | -3c / -2c |
| KXHYPE15M | 1986 | -3c (632) | -1c (670) | -6c / -1c | +0c / -1c |
| KXNEAR15M | 2023 | -5c (674) | +1c (699) | -5c / +2c | -5c / -0c |
| KXSOL15M | 2060 | -4c (582) | -2c (633) | -7c / +0c | -0c / -4c |
| KXXRP15M | 1983 | -4c (571) | +1c (663) | -4c / +2c | -4c / -0c |
| KXZEC15M | 1992 | -4c (632) | -0c (701) | -8c / +1c | -1c / -1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
