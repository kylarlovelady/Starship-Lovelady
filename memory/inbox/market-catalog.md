# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-13 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1404452.62 | 0.0410 / 0.0420 | 47821.52 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 20882.13 | 0.5600 / 0.5700 | 450.61 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 339.84 | 0.0000 / 0.0700 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 24947.81 | 0.0340 / 0.0350 | 0.048379 | CF Benchmarks |
| KXETH15M | ETH 15 min | 71832.29 | 0.0290 / 0.0300 | 1477.83 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 50181.37 | 0.6900 / 0.7100 | 60.7512 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 10369.24 | 0.2000 / 0.2100 | 2.5173 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 40670.80 | 0.0730 / 0.0740 | 57.6942 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 46284.15 | 0.2000 / 0.2100 | 0.782 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 13806.92 | 0.0760 / 0.0770 | 723.5044 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 13, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 13, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4796 | 50.5 | 48% | 78% (4629) | 82% (4675) | 88% (4719) | 91% (4744) | 0.130 | 0.091 | 1404452.62 |
| KXBNB15M | 4795 | 50.5 | 49% | 80% (4657) | 84% (4678) | 89% (4731) | 92% (4750) | 0.120 | 0.081 | 20882.13 |
| KXDOGE15M | 4795 | 50.5 | 49% | 78% (4672) | 83% (4691) | 89% (4724) | 92% (4753) | 0.122 | 0.084 | 24947.81 |
| KXETH15M | 4794 | 50.5 | 49% | 79% (4653) | 83% (4681) | 89% (4740) | 92% (4749) | 0.122 | 0.084 | 71832.29 |
| KXHYPE15M | 4744 | 50.0 | 49% | 79% (4581) | 84% (4644) | 88% (4678) | 92% (4698) | 0.122 | 0.083 | 50181.37 |
| KXNEAR15M | 4744 | 50.0 | 47% | 79% (4614) | 83% (4661) | 88% (4695) | 92% (4703) | 0.122 | 0.084 | 10369.24 |
| KXSOL15M | 4743 | 50.0 | 48% | 78% (4585) | 83% (4647) | 88% (4690) | 91% (4690) | 0.123 | 0.088 | 40670.80 |
| KXXRP15M | 4743 | 50.0 | 49% | 78% (4616) | 82% (4623) | 88% (4680) | 92% (4703) | 0.125 | 0.087 | 46284.15 |
| KXZEC15M | 4742 | 50.0 | 48% | 80% (4614) | 83% (4652) | 88% (4688) | 92% (4702) | 0.124 | 0.083 | 13806.92 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2297) | 49% (2491) | 46% / 49% | 48% / 49% |
| KXBNB15M | 49% (2336) | 48% (2451) | 49% / 48% | 50% / 48% |
| KXDOGE15M | 48% (2333) | 50% (2454) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2325) | 50% (2461) | 45% / 51% | 49% / 49% |
| KXHYPE15M | 48% (2303) | 49% (2433) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2245) | 48% (2491) | 46% / 49% | 46% / 48% |
| KXSOL15M | 47% (2285) | 49% (2450) | 45% / 50% | 49% / 48% |
| KXXRP15M | 48% (2323) | 51% (2412) | 48% / 51% | 47% / 50% |
| KXZEC15M | 46% (2282) | 50% (2452) | 46% / 51% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1497 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 732 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 592 | 51% | 50c | +1c |
| KXBTC15M | 60-80c | 631 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1344 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1566 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 646 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 539 | 51% | 50c | +1c |
| KXBNB15M | 60-80c | 608 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1436 | 93% | 93c | +0c |
| KXDOGE15M | 0-20c | 1528 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 658 | 28% | 29c | -1c |
| KXDOGE15M | 40-60c | 547 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 631 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1431 | 93% | 93c | +1c |
| KXETH15M | 0-20c | 1544 | 8% | 7c | +0c |
| KXETH15M | 20-40c | 666 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 545 | 47% | 50c | -3c |
| KXETH15M | 60-80c | 627 | 69% | 71c | -1c |
| KXETH15M | 80-100c | 1412 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1554 | 7% | 7c | +0c |
| KXHYPE15M | 20-40c | 621 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 530 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 582 | 71% | 70c | +0c |
| KXHYPE15M | 80-100c | 1457 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1568 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 652 | 31% | 29c | +1c |
| KXNEAR15M | 40-60c | 515 | 46% | 50c | -3c |
| KXNEAR15M | 60-80c | 590 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1419 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1522 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 664 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 528 | 50% | 50c | -1c |
| KXSOL15M | 60-80c | 619 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1410 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1520 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 629 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 574 | 49% | 50c | -1c |
| KXXRP15M | 60-80c | 559 | 67% | 71c | -3c |
| KXXRP15M | 80-100c | 1461 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1547 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 648 | 29% | 29c | +0c |
| KXZEC15M | 40-60c | 511 | 50% | 50c | -0c |
| KXZEC15M | 60-80c | 599 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1437 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1804 | -6c (460) | +2c (524) | -9c / +3c | -3c / +1c |
| KXDOGE15M | 1846 | -6c (511) | +2c (602) | -5c / +0c | -6c / +5c |
| KXETH15M | 1839 | -4c (433) | +0c (514) | -4c / +2c | -3c / -1c |
| KXHYPE15M | 1749 | -3c (553) | -0c (580) | -5c / -1c | -1c / +0c |
| KXNEAR15M | 1770 | -5c (583) | +2c (612) | -4c / +2c | -5c / +1c |
| KXSOL15M | 1821 | -5c (511) | -0c (559) | -7c / -0c | -2c / -1c |
| KXXRP15M | 1776 | -4c (510) | +0c (597) | -4c / +2c | -4c / -1c |
| KXZEC15M | 1767 | -4c (550) | +0c (618) | -6c / +0c | -3c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
