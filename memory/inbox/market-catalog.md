# Kalshi 15-minute crypto series: catalogue and predictability

Generated 2026-12-12 04:40. Read-only; from Kalshi's settled rounds and 1-minute candles, cached and growing (each run adds the new rounds).

## Catalogue (what exists right now; volume = contracts traded so far in the open round)

| series | title | open round volume | bid / ask now | strike | resolves on |
|---|---|---|---|---|---|
| KXBTC15M | BTC 15 min | 1163929.94 | 0.2200 / 0.2300 | 47668.47 | CF Benchmarks |
| KXADA15M | Cardano 15 Minute | - | - / - | - | CF Benchmarks |
| KXBCH15M | Bitcoin Cash 15 Minute | - | - / - | - | CF Benchmarks |
| KXBNB15M | BNB 15 min | 16697.95 | 0.3400 / 0.3500 | 449.92 | CF Benchmarks |
| KXCRYPTOCOMP15M | Crypto Comparison 15 minute | - | - / - | - | CF Benchmarks |
| KXCRYPTOLEAD15M | Coin Race 15 minutes | 56.47 | 0.1200 / 0.1700 | - | CF Benchmarks |
| KXDOGE15M | DOGE 15 min | 32772.45 | 0.3100 / 0.3200 | 0.047699 | CF Benchmarks |
| KXETH15M | ETH 15 min | 71744.14 | 0.2500 / 0.2600 | 1462.47 | CF Benchmarks |
| KXHYPE15M | HYPE 15 min | 30280.38 | 0.1100 / 0.1200 | 60.0774 | CF Benchmarks |
| KXNEAR15M | NEAR 15m | 22028.44 | 0.1800 / 0.1900 | 2.5461 | CF Benchmarks |
| KXSOL15M | SOL 15 min | 57037.73 | 0.6500 / 0.6600 | 57.9483 | CF Benchmarks |
| KXTON15M | TON 15m | - | - / - | - | CF Benchmarks |
| KXXRP15M | XRP 15 min | 37936.36 | 0.4600 / 0.4700 | 0.7806 | CF Benchmarks |
| KXZEC15M | Zcash 15min | 34195.27 | 0.4200 / 0.4300 | 746.421 | CF Benchmarks |

Rule text on a BTC round (Kalshi): If the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:45 AM EST on Dec 12, 2026 is at least the simple average of the sixty seconds of CF Benchmarks' BRTI before 5:30 AM EST on December 12, 2026, then the market resolves to Yes.

Multi-outcome series (KXCRYPTOCOMP15M, KXCRYPTOLEAD15M) are listed but not analysed here.

## Predictability (higher favourite-right EARLIER and lower Brier = decided earlier = more predictable)

| series | rounds cached | span (days) | UP share | fav-right 7 min | 5 min | 3 min | 2 min | Brier 5 min | Brier 3 min | open round volume now |
|---|---|---|---|---|---|---|---|---|---|---|
| KXBTC15M | 4700 | 49.5 | 48% | 78% (4534) | 81% (4579) | 88% (4623) | 91% (4652) | 0.130 | 0.092 | 1163929.94 |
| KXBNB15M | 4699 | 49.5 | 49% | 80% (4562) | 84% (4587) | 89% (4635) | 92% (4654) | 0.120 | 0.082 | 16697.95 |
| KXDOGE15M | 4699 | 49.5 | 49% | 78% (4579) | 83% (4600) | 89% (4629) | 92% (4660) | 0.121 | 0.084 | 32772.45 |
| KXETH15M | 4698 | 49.5 | 48% | 79% (4561) | 83% (4586) | 89% (4645) | 92% (4654) | 0.122 | 0.084 | 71744.14 |
| KXHYPE15M | 4648 | 49.0 | 49% | 79% (4488) | 84% (4548) | 88% (4584) | 92% (4604) | 0.122 | 0.083 | 30280.38 |
| KXNEAR15M | 4648 | 49.0 | 47% | 79% (4526) | 83% (4569) | 88% (4600) | 92% (4609) | 0.122 | 0.083 | 22028.44 |
| KXSOL15M | 4647 | 49.0 | 48% | 78% (4495) | 83% (4554) | 88% (4598) | 91% (4597) | 0.123 | 0.087 | 57037.73 |
| KXXRP15M | 4647 | 49.0 | 49% | 77% (4524) | 82% (4529) | 88% (4586) | 92% (4608) | 0.125 | 0.087 | 37936.36 |
| KXZEC15M | 4646 | 49.0 | 48% | 80% (4521) | 82% (4560) | 88% (4592) | 92% (4608) | 0.125 | 0.083 | 34195.27 |

## Memory: P(UP) after an UP round vs after a DOWN round (rounds exactly 15 minutes apart; older half / newer half in brackets)

| series | after UP (n) | after DOWN (n) | older half: up / down | newer half: up / down |
|---|---|---|---|---|
| KXBTC15M | 46% (2239) | 49% (2453) | 46% / 49% | 47% / 49% |
| KXBNB15M | 49% (2279) | 48% (2412) | 49% / 48% | 49% / 48% |
| KXDOGE15M | 48% (2283) | 50% (2408) | 46% / 50% | 50% / 49% |
| KXETH15M | 47% (2266) | 50% (2424) | 45% / 51% | 48% / 49% |
| KXHYPE15M | 48% (2250) | 49% (2390) | 48% / 49% | 48% / 49% |
| KXNEAR15M | 46% (2196) | 48% (2444) | 46% / 48% | 46% / 48% |
| KXSOL15M | 47% (2238) | 49% (2401) | 45% / 50% | 49% / 48% |
| KXXRP15M | 48% (2272) | 50% (2367) | 48% / 51% | 47% / 50% |
| KXZEC15M | 47% (2238) | 50% (2400) | 46% / 50% | 47% / 49% |

## Calibration at 5 minutes out (did the price mean what it said?)

| series | price bucket (YES mid) | rounds | YES won | avg mid | gap |
|---|---|---|---|---|---|
| KXBTC15M | 0-20c | 1471 | 9% | 8c | +1c |
| KXBTC15M | 20-40c | 716 | 27% | 29c | -2c |
| KXBTC15M | 40-60c | 581 | 50% | 50c | +0c |
| KXBTC15M | 60-80c | 613 | 67% | 70c | -3c |
| KXBTC15M | 80-100c | 1319 | 92% | 93c | -1c |
| KXBNB15M | 0-20c | 1540 | 7% | 7c | +0c |
| KXBNB15M | 20-40c | 634 | 29% | 29c | -0c |
| KXBNB15M | 40-60c | 528 | 50% | 50c | -0c |
| KXBNB15M | 60-80c | 592 | 70% | 70c | -1c |
| KXBNB15M | 80-100c | 1405 | 93% | 93c | -0c |
| KXDOGE15M | 0-20c | 1504 | 7% | 7c | -0c |
| KXDOGE15M | 20-40c | 642 | 28% | 29c | -1c |
| KXDOGE15M | 40-60c | 535 | 50% | 50c | +0c |
| KXDOGE15M | 60-80c | 614 | 68% | 70c | -2c |
| KXDOGE15M | 80-100c | 1404 | 94% | 93c | +1c |
| KXETH15M | 0-20c | 1522 | 8% | 8c | +0c |
| KXETH15M | 20-40c | 649 | 31% | 29c | +2c |
| KXETH15M | 40-60c | 532 | 46% | 50c | -4c |
| KXETH15M | 60-80c | 613 | 69% | 71c | -2c |
| KXETH15M | 80-100c | 1382 | 93% | 93c | +0c |
| KXHYPE15M | 0-20c | 1526 | 7% | 7c | +0c |
| KXHYPE15M | 20-40c | 611 | 28% | 29c | -1c |
| KXHYPE15M | 40-60c | 519 | 50% | 50c | +0c |
| KXHYPE15M | 60-80c | 559 | 70% | 70c | +0c |
| KXHYPE15M | 80-100c | 1433 | 92% | 93c | -1c |
| KXNEAR15M | 0-20c | 1539 | 7% | 8c | -1c |
| KXNEAR15M | 20-40c | 634 | 31% | 29c | +1c |
| KXNEAR15M | 40-60c | 503 | 46% | 50c | -4c |
| KXNEAR15M | 60-80c | 579 | 65% | 70c | -5c |
| KXNEAR15M | 80-100c | 1393 | 93% | 93c | -0c |
| KXSOL15M | 0-20c | 1497 | 8% | 7c | +1c |
| KXSOL15M | 20-40c | 647 | 27% | 29c | -2c |
| KXSOL15M | 40-60c | 513 | 50% | 50c | -1c |
| KXSOL15M | 60-80c | 606 | 68% | 70c | -3c |
| KXSOL15M | 80-100c | 1384 | 93% | 93c | +0c |
| KXXRP15M | 0-20c | 1496 | 8% | 7c | +0c |
| KXXRP15M | 20-40c | 613 | 33% | 29c | +4c |
| KXXRP15M | 40-60c | 558 | 48% | 50c | -1c |
| KXXRP15M | 60-80c | 546 | 67% | 71c | -4c |
| KXXRP15M | 80-100c | 1434 | 92% | 93c | -0c |
| KXZEC15M | 0-20c | 1522 | 7% | 7c | +0c |
| KXZEC15M | 20-40c | 629 | 30% | 29c | +1c |
| KXZEC15M | 40-60c | 493 | 50% | 50c | +0c |
| KXZEC15M | 60-80c | 586 | 67% | 71c | -4c |
| KXZEC15M | 80-100c | 1416 | 92% | 93c | -1c |

## Lead / lag: does BTC's 5-minute price tell us about this coin beyond the coin's own price? (own mid 20-80c; older / newer half in brackets)

| series | rounds | outcome minus own mid when BTC mid >= 70c (n) | when BTC mid <= 30c (n) | older half: high / low | newer half: high / low |
|---|---|---|---|---|---|
| KXBNB15M | 1765 | -7c (448) | +3c (513) | -10c / +3c | -4c / +2c |
| KXDOGE15M | 1801 | -6c (494) | +2c (588) | -5c / +1c | -7c / +4c |
| KXETH15M | 1795 | -4c (422) | +1c (501) | -3c / +2c | -5c / -0c |
| KXHYPE15M | 1705 | -4c (533) | -0c (568) | -5c / -1c | -3c / +0c |
| KXNEAR15M | 1729 | -5c (569) | +1c (598) | -4c / +2c | -5c / -0c |
| KXSOL15M | 1776 | -5c (490) | -0c (550) | -7c / +0c | -3c / -0c |
| KXXRP15M | 1731 | -4c (489) | +0c (583) | -3c / +2c | -4c / -1c |
| KXZEC15M | 1717 | -4c (531) | +1c (603) | -6c / -0c | -3c / +1c |

## How to read this

- 'More predictable' has two meanings: (1) decided earlier (high favourite-right rate and low Brier early); the market already prices that, so it is not money by itself; (2) mis-priced (calibration gap, memory, lead/lag), which is the only thing that makes money.
- All the coins move together with BTC, so ten series agreeing is NOT ten independent confirmations: the same market-wide moves show up in every one. Judge by the older-half / newer-half columns and by sample size.
- Thin markets: compare the open-round volume column; a $1,000 bet would move the thin ones.
- Gaps under about 10c per bucket, or a few percent in the memory table, are noise at these sizes. Anything that holds up gets the bootstrap and older/newer test before it is believed.
- Practice only. Standing rule is BTC only for real trading; this study is data, not a change to what the agent bets on.
