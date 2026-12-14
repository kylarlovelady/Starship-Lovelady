# Kalshi strategies: what was tried, what happened, what was retired (2026-11-28)

Kylar asked for a cleanup after weeks of testing. Results are practice money, after fees, from `markets/leaderboard.py` (run 2026-11-28). Nothing was deleted: the code stays in `markets/sim.py` under `VARIANTS_RETIRED`, the history stays in `~/market-data/trades.jsonl`, and `variants.json` on the Pi is untouched (just not loaded).

## Verdict
- Almost everything lost after fees. Only `v_edge10_s100_dd` (+$554) and `v_edge10_s100` (+$230) are positive over all time, and both lost money in the second half of their history, so neither is proven.
- Flipping the plain hold strategies does NOT work: flipped `hold`, `v_hold_s*` all lose too (about the fee cost). The coin has no side that wins; the fee is the loss.
- Flip results for the take-profit family (+70% to +90%) are NOT trustworthy: the flip test only covers rounds where the original never sold, which are exactly the rounds that went against it. That is selection bias. Real test: `v_take25_flip` forward on unseen rounds (started 2026-11-28).
- Size made losers lose faster (`v_hold_s500` -$24.6k, `v_take25_s500` -$38k): same rate of loss per dollar, bigger dollars.

## Still trading (7 practice wallets)
`v_mult25` (Kylar's strategy), `v_edge10_s100`, `v_edge10_s100_dd`, `v_hold_s100` (plain baseline), `v_take25` (Kylar's early idea), `v_take25_flip` (the new forward test of its opposite), `v_snipe` (near break-even, small stakes). Plus the base strategies (`hold`, distance, signals, trend, flow, mood, swing, run) as comparison baselines.

## Retired variants (results at retirement)
| strategy | rounds | profit | win% | ret per $ | 1st half | 2nd half |
|---|---|---|---|---|---|---|
| v_hold_s10 | 1561 | -376 | 60% | -4.5% | -107 | -268 |
| v_hold | 1343 | -995 | 61% | -4.6% | -528 | -467 |
| v_hold_after120 | 1457 | -959 | 64% | -4.6% | -260 | -699 |
| v_one_shot | 1815 | -559 | 59% | -4.6% | -174 | -385 |
| v_hold_s250_wild | 811 | -5710 | 59% | -5.4% | -2315 | -3396 |
| v_hold_s25 | 1561 | -1329 | 60% | -5.4% | -390 | -939 |
| v_hold_s50 | 1561 | -2659 | 60% | -5.8% | -821 | -1837 |
| v_take25_s10 | 1561 | -494 | 72% | -5.9% | -190 | -304 |
| v_hold_s500 | 1561 | -24611 | 60% | -5.9% | -5097 | -19514 |
| v_late | 1407 | -1909 | 43% | -6.1% | -787 | -1122 |
| v_hold_after60 | 1530 | -1413 | 62% | -6.3% | -826 | -586 |
| v_no_cut | 1815 | -2881 | 48% | -6.7% | -2069 | -811 |
| v_hold_s250 | 1561 | -14162 | 60% | -6.7% | -3853 | -10309 |
| v_hold_s250_cheap100 | 1373 | -11714 | 60% | -6.8% | -3459 | -8255 |
| v_trail | 1810 | -3256 | 42% | -7.6% | -2166 | -1090 |
| v_trail_wide | 1810 | -3256 | 42% | -7.6% | -2166 | -1090 |
| v_take30 | 1561 | -1643 | 73% | -7.7% | -575 | -1068 |
| v_hold_s250_agree | 1198 | -10212 | 60% | -7.7% | -3321 | -6891 |
| v_take100 | 1560 | -1833 | 62% | -7.8% | -700 | -1133 |
| v_take40 | 1561 | -1739 | 70% | -7.8% | -643 | -1096 |
| v_cut_loose | 1815 | -3263 | 45% | -7.8% | -1988 | -1275 |
| v_take20 | 1561 | -1586 | 77% | -7.8% | -593 | -993 |
| v_adds | 1815 | -3628 | 42% | -7.9% | -2412 | -1216 |
| v_take75 | 1561 | -1986 | 63% | -8.4% | -678 | -1307 |
| v_take50 | 1561 | -1940 | 67% | -8.6% | -898 | -1042 |
| v_take5 | 1561 | -1592 | 86% | -9.7% | -785 | -807 |
| v_take15 | 1561 | -1875 | 79% | -9.8% | -762 | -1113 |
| v_take25_s50 | 1561 | -3996 | 74% | -10.2% | -1551 | -2445 |
| v_take25_s250 | 1561 | -19461 | 75% | -10.9% | -8222 | -11238 |
| v_flow_flip | 452 | -1991 | 30% | -11.2% | -657 | -1334 |
| v_take10 | 1560 | -2003 | 82% | -11.4% | -868 | -1135 |
| v_take25_cheap | 846 | -1393 | 69% | -11.5% | -657 | -737 |
| v_mood_flip | 1400 | -4983 | 30% | -11.6% | -3743 | -1240 |
| v_take25_s500 | 1561 | -38374 | 75% | -11.7% | -17010 | -21364 |
| v_cut_tight | 661 | -1993 | 34% | -14.2% | -1501 | -491 |
| v_hold_s250_cheap100_dd | 29 | -966 | 48% | -50.2% | -749 | -217 |
| v_hold_s250_dd | 25 | -956 | 48% | -58.6% | -690 | -266 |

## Auto-invented experiments `v_x*` (all retired, innovator switched off)
40 experiments, profit range -4279 to -371, none consistently positive. They were made by `innovate.py` by changing one setting of a top performer; it is now off unless the environment variable INNOVATE=1 is set. Full table: `memory/inbox/kalshi-leaderboard.md`.

## Next
- Read `v_take25_flip` and `v_mult25` after about 300 rounds each, with paired comparisons against `v_take25` and `hold` on the same rounds.
- Live stays OFF until Kylar says go.

## 2026-12-12 retired from the active set (results since the Nov 28 restart)
- `v_mult25_stop40` -$984 (112 rounds), `v_mult40` -$981 (58), `v_mult40_stop40` -$983 (59): wiped out and stopped trading; the loss cut and the +40% target both made Kylar's strategy worse. `v_take25_flip` -$1,306 (624 rounds): the opposite bet loses too. Code kept in `VARIANTS_RETIRED`. `v_mult25` (Kylar's original) stays.

## 2026-12-13 retired: `v_mult25` (filtered copy)
Result -$486 over 107 rounds (64% wins). Not a fair test: the agent's old learned filters in buy() blocked most of its bets. Replaced by `v_mult25_raw` (same rule, filters off, fresh $1,000). Same bug had limited the candle wallets for their first day; fixed at the same time.
