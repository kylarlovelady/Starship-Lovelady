# Multi-market backtest (queue 160, Sun 13 23:51, practice only)
```
MULTI-MARKET BACKTEST. Markets with 60+ rounds cached: GOLD 452 rounds (median spread 1c), BTC 668 rounds (median spread 1c), WTI 484 rounds (median spread 1c), BRENT 500 rounds (median spread 2c), SI
4332 strategy x market tests. A result is real only if t >= 3.5 and both halves positive (luck alone gives many t of 2 to 3 when this many things are tried).

A) BEST 20 strategy x market (return per dollar bet after fees; t-stat; win%; first/second half mean)
  market     strategy                   bets   return       t   win% 1st half 2nd half
  SILVER     eng_with@10 tp25             73   +18.4%    2.52    85%   +17.2%   +19.5%
  SILVER     eng_with@10 tp10             73   +13.3%    2.29    89%   +12.8%   +13.9%
  SILVER     eng_with@10 tp40             73   +18.2%    2.25    81%   +17.1%   +19.3%
  USDJPY     fav@12 hold                 468    +6.4%    2.02    73%   +15.4%    -2.7%
  INX        mom_with@2 hold              60   +22.9%    1.99    87%   +36.8%    +8.9%
  EURUSD     eng_with@8 hold              83   +26.5%    1.96    73%   +11.7%   +41.0%
  INX        mom_with@2 tp50              60   +20.2%    1.91    87%   +32.7%    +7.8%
  INX        mom_with@2 tp40              60   +18.8%    1.80    87%   +29.9%    +7.8%
  INX        mom_with@2 tp25_sl40         60   +17.2%    1.72    87%   +28.0%    +6.4%
  EURUSD     eng_with@8 tp40              83   +19.1%    1.70    80%    +4.1%   +33.8%
  EURUSD     eng_with@8 tp50              83   +19.8%    1.69    77%    +7.6%   +31.7%
  EURUSD     eng_with@8 tp25              83   +18.1%    1.67    83%    +3.3%   +32.6%
  USDJPY     fav@12 tp50                 468    +4.8%    1.61    74%   +11.6%    -1.9%
  INX        mom_with@2 tp25              60   +15.8%    1.54    87%   +26.8%    +4.8%
  SILVER     eng_with@10 tp50             73   +13.2%    1.54    77%   +13.9%   +12.6%
  AUDUSD     mom_with@2 hold             197    +8.3%    1.50    81%    +6.6%   +10.0%
  NATGAS     fav@2 hold                  271    +3.7%    1.44    88%    +2.8%    +4.7%
  INX        mom_with@2 tp10              60   +14.7%    1.44    87%   +25.6%    +3.9%
  EURUSD     eng_with@8 tp10              83   +15.3%    1.44    86%    +0.5%   +29.6%
  USDJPY     fav@12 tp40                 468    +4.1%    1.42    76%   +10.8%    -2.7%

B) PASS the bar (t >= 3.5 and both halves positive): 0 of 4332 tests

C) POOLED across all markets, per strategy (best 12 by t, then the 6 worst = the opposite side to test)
  eng_with@8 hold             986 bets    -0.6%  t -0.19
  eng_fade@4 hold             874 bets    -2.9%  t -0.38
  eng_fade@2 tp10             598 bets    -4.3%  t -0.47
  eng_fade@2 tp40             598 bets    -5.0%  t -0.55
  eng_fade@2 tp25             598 bets    -5.4%  t -0.59
  eng_fade@2 tp50             598 bets    -5.8%  t -0.63
  eng_fade@2 hold             598 bets    -7.4%  t -0.71
  eng_fade@12 hold            943 bets    -3.4%  t -0.79
  eng_with@8 tp40             986 bets    -2.2%  t -0.89
  eng_with@8 tp50             986 bets    -2.9%  t -1.16
  mom_with@6 hold            4852 bets    -1.5%  t -1.31
  eng_fade@6 hold             934 bets    -8.4%  t -1.37
  dog@6 tp25_sl40            5866 bets   -22.6%  t -22.26
  prev_same@8 tp25_sl40      6396 bets   -15.4%  t -22.97
  dog@12 tp25_sl40           6610 bets   -15.9%  t -24.01
  dog@10 tp25_sl40           6594 bets   -19.0%  t -25.97
  mom_fade@8 tp25_sl40       5190 bets   -22.0%  t -26.06
  dog@8 tp25_sl40            6390 bets   -24.1%  t -30.64

D) PER-SESSION CELLS passing (120+ bets, t >= 4, both halves positive); luck would give about 1 in 30,000 at this bar
  0 cells pass of 1344 cells with 120+ bets

E) SESSIONS in general (all strategies and markets pooled, return per dollar): is any time of day easier?
  Wkday London           327312 bets  -10.5%
  Wkday NY open          142548 bets  -10.8%
  Wkday NY pm            235428 bets  -13.0%
  Wkday evening          167412 bets  -11.5%
  Wkday overnight        302856 bets  -11.2%
  Wkend London            10140 bets   -6.5%
  Wkend NY open            4164 bets  -15.6%
  Wkend NY pm              6660 bets   -6.7%
  Wkend evening           24888 bets  -10.7%
  Wkend overnight         83424 bets   -8.7%
```
