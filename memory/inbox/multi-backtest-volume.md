# Multi-market backtest (queue 161 (with volume signals), Mon 14 01:22, practice only)
```
MULTI-MARKET BACKTEST. Markets with 60+ rounds cached: GOLD 452 rounds (median spread 1c), BTC 668 rounds (median spread 1c), WTI 484 rounds (median spread 1c), BRENT 500 rounds (median spread 2c), SI
7914 strategy x market tests. A result is real only if t >= 3.5 and both halves positive (luck alone gives many t of 2 to 3 when this many things are tried).

A) BEST 20 strategy x market (return per dollar bet after fees; t-stat; win%; first/second half mean)
  market     strategy                   bets   return       t   win% 1st half 2nd half
  WTI        vhi_fav@8 hold               73   +16.1%    2.81    89%   +13.9%   +18.2%
  GBPUSD     vhi_fav@6 tp25               97   +11.1%    2.76    91%    +8.7%   +13.4%
  10YRRATE   vsp_fav@8 hold               46   +17.0%    2.60    91%   +12.2%   +21.7%
  GBPUSD     vhi_fav@8 tp50              129   +10.8%    2.56    87%   +10.1%   +11.5%
  10YRRATE   vsp_fav@8 tp25               46   +12.7%    2.55    93%   +10.2%   +15.1%
  GBPUSD     vhi_fav@8 hold              129   +11.2%    2.53    86%   +11.8%   +10.7%
  GOLD       vhi_fav@12 tp25_sl40         54   +11.1%    2.52    85%    +9.3%   +12.9%
  SILVER     eng_with@10 tp25             73   +18.4%    2.52    85%   +17.2%   +19.5%
  GBPUSD     vhi_fav@10 tp50             151   +10.9%    2.48    83%   +14.8%    +7.1%
  GBPUSD     vhi_fav@6 tp40               97   +11.1%    2.46    89%    +9.6%   +12.7%
  10YRRATE   vsp_fav@8 tp50               46   +14.8%    2.41    91%    +9.3%   +20.2%
  10YRRATE   vsp_fav@8 tp10               46    +9.4%    2.36    96%    +7.5%   +11.2%
  WTI        vhi_fav@8 tp50               73   +12.2%    2.36    89%   +11.4%   +13.0%
  WTI        vlo_fav@8 tp25               66   +13.0%    2.34    88%    -5.2%   +31.1%
  WTI        vlo_fav@8 tp25_sl40          66   +11.0%    2.32    80%    -3.5%   +25.6%
  SILVER     eng_with@10 tp10             73   +13.3%    2.29    89%   +12.8%   +13.9%
  10YRRATE   vsp_fav@8 tp40               46   +13.6%    2.27    91%    +8.0%   +19.2%
  WTI        vlo_fav@2 tp10               43   +12.5%    2.26    93%   +12.4%   +12.6%
  SILVER     eng_with@10 tp40             73   +18.2%    2.25    81%   +17.1%   +19.3%
  GBPUSD     vhi_fav@10 tp40             151    +9.4%    2.24    84%   +12.1%    +6.7%

B) PASS the bar (t >= 3.5 and both halves positive): 0 of 7914 tests

C) POOLED across all markets, per strategy (best 12 by t, then the 6 worst = the opposite side to test)
  vlo_fav@2 tp50               90 bets    +9.9%  t 2.35
  vlo_fav@2 tp10               90 bets    +8.8%  t 2.31
  vlo_fav@2 tp40               90 bets    +9.4%  t 2.27
  vhi_fav@10 hold            1373 bets    +3.6%  t 2.23
  vhi_fav@10 tp50            1373 bets    +3.3%  t 2.21
  vlo_fav@2 tp25               90 bets    +9.1%  t 2.20
  vhi_fav@8 hold             1248 bets    +3.2%  t 2.06
  vlo_fav@2 hold               90 bets    +8.7%  t 1.97
  vhi_fav@8 tp50             1248 bets    +2.8%  t 1.90
  vhi_fav@8 tp40             1248 bets    +2.3%  t 1.59
  vhi_fav@10 tp40            1373 bets    +2.3%  t 1.58
  vlo_fav@2 tp25_sl40          90 bets    +4.8%  t 1.23
  dog@6 tp25_sl40            5866 bets   -22.6%  t -22.26
  prev_same@8 tp25_sl40      6396 bets   -15.4%  t -22.97
  dog@12 tp25_sl40           6610 bets   -15.9%  t -24.01
  dog@10 tp25_sl40           6594 bets   -19.0%  t -25.97
  mom_fade@8 tp25_sl40       5190 bets   -22.0%  t -26.06
  dog@8 tp25_sl40            6390 bets   -24.1%  t -30.64

D) PER-SESSION CELLS passing (120+ bets, t >= 4, both halves positive); luck would give about 1 in 30,000 at this bar
  0 cells pass of 1344 cells with 120+ bets

E) SESSIONS in general (all strategies and markets pooled, return per dollar): is any time of day easier?
  Wkday London           412104 bets  -10.5%
  Wkday NY open          172020 bets  -10.6%
  Wkday NY pm            282414 bets  -12.9%
  Wkday evening          210516 bets  -11.1%
  Wkday overnight        373128 bets  -11.1%
  Wkend London            11682 bets   -6.3%
  Wkend NY open            4284 bets  -15.1%
  Wkend NY pm              6672 bets   -6.7%
  Wkend evening           30198 bets  -10.3%
  Wkend overnight         96804 bets   -8.6%
```
