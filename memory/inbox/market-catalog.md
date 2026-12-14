# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-14 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 983615.26 | 0.8400 / 0.8500 | 46801.14 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 3657.30 | 0.9460 / 0.9490 | 444.74 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 205.19 | 0.0000 / 0.0300 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 15590.07 | 0.4500 / 0.4600 | 0.047397 | CF Benchmarks |
| KXETH15M | ETH 15 min | 55831.14 | 0.9830 / 0.9840 | 1453.8 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 9683.21 | 0.9860 / 0.9870 | 61.2926 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 12570.32 | 0.6000 / 0.6200 | 2.5075 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 16532.52 | 0.9650 / 0.9690 | 57.1745 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 26581.87 | 0.8700 / 0.8800 | 0.776 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 12010.74 | 0.9200 / 0.9210 | 712.8644 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 14, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 14, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4892 | 51.5 | 48% | 78% (4721) | 82% (4769) | 88% (4813) | 91% (4840) | 0.130 | 0.091 | 983615.26 |
| KXBNB15M | 4891 | 51.5 | 49% | 80% (4746) | 84% (4773) | 89% (4826) | 92% (4845) | 0.120 | 0.082 | 3657.30 |
| KXDOGE15M | 4891 | 51.5 | 49% | 78% (4765) | 83% (4786) | 89% (4820) | 92% (4849) | 0.121 | 0.084 | 15590.07 |
| KXETH15M | 4890 | 51.5 | 49% | 79% (4744) | 83% (4775) | 89% (4836) | 92% (4844) | 0.122 | 0.083 | 55831.14 |
| KXHYPE15M | 4840 | 51.0 | 49% | 79% (4675) | 84% (4738) | 88% (4774) | 92% (4791) | 0.122 | 0.083 | 9683.21 |
| KXNEAR15M | 4840 | 51.0 | 47% | 79% (4706) | 83% (4754) | 88% (4788) | 92% (4799) | 0.122 | 0.083 | 12570.32 |
| KXSOL15M | 4839 | 51.0 | 48% | 79% (4676) | 83% (4743) | 88% (4785) | 91% (4786) | 0.123 | 0.087 | 16532.52 |
| KXXRP15M | 4839 | 51.0 | 49% | 77% (4711) | 82% (4717) | 88% (4773) | 92% (4796) | 0.125 | 0.087 | 26581.87 |
| KXZEC15M | 4838 | 51.0 | 48% | 80% (4709) | 83% (4747) | 89% (4784) | 92% (4797) | 0.123 | 0.082 | 12010.74 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 47% (2344) | 49% (2540) | 45% / 49% | 48% / 49% |
| KXBNB15M | 49% (2383) | 48% (2500) | 49% / 49% | 50% / 47% |
| KXDOGE15M | 48% (2380) | 50% (2503) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2372) | 50% (2510) | 45% / 51% | 49% / 48% |
| KXHYPE15M | 48% (2355) | 49% (2477) | 48% / 49% | 49% / 49% |
| KXNEAR15M | 46% (2288) | 48% (2544) | 46% / 48% | 46% / 49% |
| KXSOL15M | 47% (2328) | 49% (2503) | 45% / 50% | 49% / 48% |
| KXXRP15M | 47% (2368) | 51% (2463) | 48% / 51% | 47% / 50% |
| KXZEC15M | 47% (2327) | 50% (2503) | 46% / 51% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1525 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 745 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 600 | 51% | 50c | +1c |
| KXBTC15M | 60-80c | 652 | 68% | 70c | -3c |
| KXBTC15M | 80-100c | 1370 | 92% | 93c | -0c |
| KXBNB15M | 0-20c | 1596 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 660 | 29% | 29c | -1c |
| KXBNB15M | 40-60c | 548 | 52% | 50c | +2c |
| KXBNB15M | 60-80c | 619 | 69% | 70c | -1c |
| KXBNB15M | 80-100c | 1468 | 93% | 93c | +0c |
| KXDOGE15M | 0-20c | 1559 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 669 | 28% | 29c | -2c |
| KXDOGE15M | 40-60c | 555 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 645 | 69% | 70c | -2c |
| KXDOGE15M | 80-100c | 1463 | 93% | 93c | +0c |
| KXETH15M | 0-20c | 1576 | 7% | 7c | +0c |
| KXETH15M | 20-40c | 679 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 551 | 46% | 50c | -3c |
| KXETH15M | 60-80c | 641 | 69% | 71c | -1c |
| KXETH15M | 80-100c | 1443 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1576 | 7% | 7c | +0c |
| KXHYPE15M | 20-40c | 636 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 544 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 594 | 71% | 70c | +0c |
| KXHYPE15M | 80-100c | 1490 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1598 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 664 | 30% | 29c | +1c |
| KXNEAR15M | 40-60c | 526 | 47% | 50c | -3c |
| KXNEAR15M | 60-80c | 602 | 65% | 70c | -6c |
| KXNEAR15M | 80-100c | 1450 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1552 | 8% | 7c | +0c |
| KXSOL15M | 20-40c | 677 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 539 | 49% | 50c | -1c |
| KXSOL15M | 60-80c | 633 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1438 | 93% | 93c | -0c |
| KXXRP15M | 0-20c | 1550 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 641 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 583 | 48% | 50c | -2c |
| KXXRP15M | 60-80c | 572 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1493 | 93% | 93c | -0c |
| KXZEC15M | 0-20c | 1581 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 663 | 29% | 29c | +0c |
| KXZEC15M | 40-60c | 517 | 50% | 50c | -0c |
| KXZEC15M | 60-80c | 607 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1470 | 93% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1838 | -6c (470) | +3c (528) | -9c / +3c | -3c / +2c |
| KXDOGE15M | 1879 | -6c (522) | +3c (607) | -5c / +0c | -7c / +5c |
| KXETH15M | 1872 | -4c (445) | +0c (518) | -4c / +1c | -4c / -1c |
| KXHYPE15M | 1790 | -3c (566) | -1c (595) | -5c / -0c | -2c / -1c |
| KXNEAR15M | 1805 | -5c (597) | +1c (623) | -5c / +2c | -5c / -0c |
| KXSOL15M | 1859 | -4c (523) | -1c (570) | -7c / -0c | -2c / -1c |
| KXXRP15M | 1810 | -4c (520) | +0c (607) | -3c / +2c | -4c / -2c |
| KXZEC15M | 1796 | -4c (558) | +0c (628) | -7c / -0c | -2c / +0c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
