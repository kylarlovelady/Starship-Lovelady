# Multi-market backtest (queue 153, Sun 13 22:58, practice only)
```
MULTI-MARKET BACKTEST. Markets with 60+ rounds cached: GOLD 448 rounds (median spread 1c), BTC 664 rounds (median spread 1c), WTI 480 rounds (median spread 1c), BRENT 496 rounds (median spread 2c), SI
1788 strategy x market tests. A result is real only if t >= 3.5 and both halves positive (luck alone gives many t of 2 to 3 when this many things are tried).

A) BEST 20 strategy x market (return per dollar bet after fees; t-stat; win%; first/second half mean)
  market     strategy                   bets   return       t   win% 1st half 2nd half
  SILVER     eng_with@10 tp25             72   +18.4%    2.49    85%   +17.2%   +19.6%
  SILVER     eng_with@10 tp10             72   +13.4%    2.26    89%   +12.8%   +13.9%
  SILVER     eng_with@10 tp40             72   +18.2%    2.23    81%   +17.1%   +19.4%
  SILVER     eng_with@10 tp50             72   +13.2%    1.52    76%   +13.9%   +12.5%
  COPPER     eng_fade@4 hold              51   +49.0%    1.46    45%   -25.2%  +120.3%
  WTI        eng_with@2 tp50              51   +13.2%    1.35    80%   +25.4%    +1.4%
  COPPER     eng_with@8 hold              51   +25.9%    1.33    69%    +7.8%   +43.3%
  GOLD       dog@6 hold                  387   +24.5%    1.32    24%   +25.5%   +23.5%
  WTI        eng_fade@4 hold              61   +67.9%    1.31    48%   +50.4%   +84.9%
  WTI        eng_with@2 tp40              51   +12.5%    1.28    80%   +23.9%    +1.4%
  SILVER     eng_with@10 hold             72   +12.4%    1.26    72%   +13.5%   +11.3%
  COPPER     eng_with@8 tp40              51   +14.8%    1.17    76%    -1.9%   +30.9%
  WTI        mom_with@8 hold             375    +5.1%    1.15    72%   +10.2%    +0.0%
  GOLD       eng_with@6 hold              77   +13.7%    1.14    68%   +13.6%   +13.8%
  GOLD       mom_fade@6 hold             327   +22.6%    1.12    28%   +13.1%   +32.0%
  BTC        eng_fade@2 hold              88   +46.5%    1.09    41%   +73.5%   +19.5%
  WTI        eng_with@2 tp10              51    +9.1%    1.03    82%   +18.8%    -0.2%
  COPPER     eng_fade@4 tp25              51   +13.8%    1.03    69%    +1.2%   +25.9%
  GOLD       prev_opp@6 hold             386   +14.6%    1.01    51%    -4.7%   +33.9%
  SILVER     eng_fade@4 tp40              66   +41.2%    1.01    55%   -12.3%   +94.7%

B) PASS the bar (t >= 3.5 and both halves positive): 0 of 1788 tests

C) POOLED across all markets, per strategy (best 12 by t, then the 6 worst = the opposite side to test)
  eng_fade@4 hold             421 bets   +17.8%  t 1.32
  eng_with@8 tp40             423 bets    +1.9%  t 0.53
  eng_fade@2 tp10             302 bets    +3.0%  t 0.21
  eng_fade@4 tp40             421 bets    +1.0%  t 0.12
  eng_fade@4 tp50             421 bets    +0.9%  t 0.10
  eng_fade@2 tp40             302 bets    +1.0%  t 0.07
  eng_fade@2 tp25             302 bets    +0.9%  t 0.06
  eng_fade@2 hold             302 bets    +0.9%  t 0.05
  prev_opp@6 hold            2579 bets    +0.2%  t 0.05
  eng_fade@4 tp25             421 bets    +0.3%  t 0.03
  eng_with@8 hold             423 bets    +0.1%  t 0.02
  eng_fade@4 tp10             421 bets    -0.0%  t -0.00
  dog@12 tp25_sl40           2878 bets   -11.4%  t -11.40
  dog@6 tp25_sl40            2582 bets   -17.4%  t -11.67
  mom_fade@8 tp25_sl40       2270 bets   -15.3%  t -11.84
  dog@8 tp10                 2787 bets   -19.8%  t -12.37
  dog@10 tp25_sl40           2865 bets   -15.5%  t -13.96
  dog@8 tp25_sl40            2787 bets   -17.9%  t -14.63

D) PER-SESSION CELLS passing (120+ bets, t >= 4, both halves positive); luck would give about 1 in 30,000 at this bar
  0 cells pass of 684 cells with 120+ bets

E) SESSIONS in general (all strategies and markets pooled, return per dollar): is any time of day easier?
  Wkday London           138492 bets   -7.3%
  Wkday NY open           56988 bets   -9.8%
  Wkday NY pm             94368 bets   -8.2%
  Wkday evening           73752 bets   -8.9%
  Wkday overnight        142668 bets   -9.3%
  Wkend London            10140 bets   -6.5%
  Wkend NY open            4164 bets  -15.6%
  Wkend NY pm              6660 bets   -6.7%
  Wkend evening           12744 bets   -9.2%
  Wkend overnight         36720 bets   -9.0%
```
