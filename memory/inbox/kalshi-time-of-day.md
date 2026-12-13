# Kalshi time-of-day study (queue 134, Sat 12 19:31, practice money only)
```
TIME-OF-DAY STUDY (practice money, after fees, New York clock). 91 strategies with 100+ rounds.

1) ALL strategies together, return per dollar staked by session (negative = the fee-and-coinflip drag; compare sessions to each other)
  days     session                    bets     profit     ret%
  Wkday    Asia/overnight 20-03      29535     -65115    -6.6%
  Wkday    London 03-09:30           26523     -71754    -7.8%
  Wkday    NY open 9:30-12           10185     +13741    +4.4%
  Wkday    NY afternoon 12-16        15555     -74876   -14.8%
  Wkday    Evening 16-20             15535     -34024    -6.8%
  Wkend    Asia/overnight 20-03      11379     -41164   -12.3%
  Wkend    London 03-09:30           11516     -10901    -3.2%
  Wkend    NY open 9:30-12            4356     -26062   -18.6%
  Wkend    NY afternoon 12-16         7003     +11752    +5.3%
  Wkend    Evening 16-20              6927     -21529    -9.7%

2) PLAIN HOLD strategy by New York hour (rounds, profit, return per dollar, win%)
  00:00    116     -180   -11.7%   57%
  01:00    125     -197   -14.4%   56%
  02:00    126     -263   -21.1%   52%
  03:00    102     -116   -12.3%   52%
  04:00    104      +29    +2.3%   59%
  05:00    118      +55    +4.4%   60%
  06:00    127     -177   -10.9%   60%
  07:00    121      -84    -6.2%   57%
  08:00    135      -17    -0.9%   56%
  09:00    121      -65    -3.4%   60%
  10:00    119      +96    +6.4%   61%
  11:00    125     -434   -24.9%   52%
  12:00    116      -30    -1.8%   59%
  13:00    118      +12    +0.8%   58%
  14:00    118     -230   -17.7%   52%
  15:00    117      -37    -2.6%   52%
  16:00    116     -314   -20.8%   53%
  17:00    117     -119    -9.4%   50%
  18:00    116     -166   -11.6%   62%
  19:00    115     +450   +23.5%   60%
  20:00    122     -474   -26.5%   58%
  21:00    115      +54    +3.8%   57%
  22:00    120     +217   +14.5%   66%
  23:00    130      +27    +1.7%   58%

3) CANDIDATES: strategy x session with >= 60 rounds, return >= +3% per dollar, and BOTH halves of history positive
  strategy               days   session                rounds    profit    ret%  1st half  2nd half
  v_hold                 Wkend  NY afternoon 12-16         61      +434  +48.1%      +363       +71
  run                    Wkend  NY afternoon 12-16        114     +1813  +41.3%     +1713       +99
  v_hold                 Wkday  NY open 9:30-12           106      +506  +30.3%      +273      +233
  v_hold_s100            Wkday  NY open 9:30-12           160     +2559  +29.2%     +1757      +802
  v_hold_after120        Wkday  NY open 9:30-12            96      +302  +24.8%       +23      +278
  v_hold_after120        Wkend  Evening 16-20              81      +255  +22.6%      +161       +94
  v_hold_s50             Wkday  NY open 9:30-12           114      +587  +20.6%      +568       +19
  v_hold_s25             Wkday  NY open 9:30-12           114      +317  +19.9%      +295       +22
  v_x16217721            Wkend  Evening 16-20              78      +357  +17.7%       +48      +310
  v_late                 Wkday  NY open 9:30-12            97      +314  +15.4%      +110      +204
  v_x88221261            Wkday  NY open 9:30-12            92      +230  +11.4%       +34      +196
  v_x8220762             Wkend  London 03-09:30           151      +390  +11.2%      +146      +244
  v_x8220762             Wkend  Asia/overnight 20-03      142      +306  +10.7%      +100      +206
  v_hold_s10             Wkday  NY open 9:30-12           114       +61  +10.0%       +34       +27
  v_edge10_s100_dd       Wkday  Asia/overnight 20-03      181      +628   +9.8%      +514      +115
  v_x52220782            Wkday  NY open 9:30-12            77      +165   +9.1%      +108       +57
  v_x64216771            Wkday  NY open 9:30-12            97      +361   +9.1%      +354        +7
  v_edge10_s100          Wkday  Asia/overnight 20-03      207     +1276   +9.1%      +816      +460
  v_no_cut               Wkday  NY open 9:30-12           140      +244   +7.2%      +185       +59
  v_x60222031            Wkend  London 03-09:30           151      +250   +7.1%      +182       +67
  v_hold_after60         Wkday  NY open 9:30-12           109      +100   +7.1%       +75       +25
  v_one_shot             Wkday  NY open 9:30-12           140       +50   +5.9%        +4       +47
  v_take25               Wkday  NY open 9:30-12           160      +116   +5.4%       +96       +20
  v_snipe                Wkday  Asia/overnight 20-03      156       +56   +5.3%       +10       +46
  v_x60222031            Wkday  London 03-09:30           334      +437   +5.2%      +162      +275
  v_x80218931            Wkday  Evening 16-20              88      +116   +5.1%       +16      +100
  v_x64216772            Wkday  London 03-09:30           335      +121   +5.0%       +47       +74
  v_x60222032            Wkday  London 03-09:30           335      +121   +5.0%       +47       +74
  v_x8220762             Wkday  London 03-09:30           334      +406   +4.9%      +152      +254
  v_x52220781            Wkday  NY open 9:30-12            92      +105   +4.6%       +93       +12
  v_x96220861            Wkday  NY afternoon 12-16        202      +187   +3.5%       +94       +93
  v_x40223631            Wkday  London 03-09:30           322       +79   +3.4%        +7       +72
  32 candidates found.

4) CHANCE CHECK: with session labels shuffled, the same filter finds 48 candidates on average (range 37 to 66, 95th percentile 59).
   Real count 32. If it is not clearly above the 95th percentile, these are luck and not a time-of-day edge.

5) BEST AND WORST single cells by return (any rounds >= 60), for reference
  v_hold                 Wkend  NY afternoon 12-16         61      +434  +48.1%  halves +363 / +71
  run                    Wkend  NY afternoon 12-16        114     +1813  +41.3%  halves +1713 / +99
  v_hold_s250            Wkend  NY afternoon 12-16         85     +4315  +36.2%  halves +4483 / -168
  v_hold_s500            Wkend  NY afternoon 12-16         85     +7985  +34.3%  halves +8501 / -516
  v_hold_s50             Wkend  NY afternoon 12-16         85      +875  +34.1%  halves +941 / -66
  v_hold                 Wkday  NY open 9:30-12           106      +506  +30.3%  halves +273 / +233
  v_hold_s25             Wkend  NY afternoon 12-16         85      +409  +30.0%  halves +450 / -41
  v_hold_s250_wild       Wkday  NY open 9:30-12            74     +2123  +29.6%  halves +3251 / -1128
  v_take25_s500          Wkday  NY afternoon 12-16        170    -10230  -27.5%  halves -3300 / -6930
  v_mood_flip            Wkend  Asia/overnight 20-03      102      -728  -27.6%  halves -617 / -111
  v_hold_s250            Wkday  NY afternoon 12-16        170     -6645  -28.4%  halves -4464 / -2180
  v_hold_s100            Wkday  NY afternoon 12-16        230     -4499  -31.5%  halves -2177 / -2322
  v_hold_s250_agree      Wkend  Asia/overnight 20-03       71     -2665  -33.3%  halves -1070 / -1595
  v_edge10_s100          Wkend  Asia/overnight 20-03       65     -1435  -34.2%  halves -591 / -844
  v_mood_flip            Wkend  NY afternoon 12-16         64      -557  -37.5%  halves -165 / -392
  run                    Wkend  NY open 9:30-12            66      -812  -44.4%  halves -734 / -78
```
old experiments moved aside
