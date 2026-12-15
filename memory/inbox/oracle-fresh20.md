# Oracle study, fresh quotes, delay 20 s (Tue 15 14:39)
```
ORACLE + POC STUDY: 7488 round-moments from 1319 rounds, last 14 days (practice, fees in).

Edge = profit per contract (dollars) after ask + fees. 1st/2nd half = first and second half of the period. FLIP = the same rule on the other side, held.
  rule                               exit       left       n   win%  avg px     edge      1st      2nd     FLIP
  oracle>0.10                        hold       12/10    145  66.2%    0.61   +0.043   +0.037   +0.047   -0.080
  oracle>0.10                        hold       12/10/8/6/4/2/1.5    476  52.9%    0.48   +0.033   +0.037   +0.030   -0.065
  oracle>0.06                        hold       12/10    543  62.2%    0.58   +0.028   +0.025   +0.031   -0.065
  oracle>0.10                        hold       4/2/1.5    217  38.7%    0.35   +0.022   +0.037   +0.012   -0.051
  poc15 follow z>2.0                 hold       8/6      128  90.6%    0.89   +0.013   +0.054   -0.022   -0.023
  oracle>0.06                        hold       12/10/8/6/4/2/1.5   1517  53.3%    0.51   +0.012   +0.005   +0.019   -0.045
  oracle>0.06                        hold       4/2/1.5    530  39.8%    0.38   +0.012   +0.019   +0.006   -0.040
  oracle>0.03                        hold       12/10   1241  60.5%    0.58   +0.012   -0.000   +0.023   -0.049
  oracle>0.03                        hold       4/2/1.5   1066  44.6%    0.43   +0.010   +0.014   +0.006   -0.038
  poc15 above/below target           hold       12/10    673  59.4%    0.57   +0.010   +0.008   +0.012   -0.047
  oracle>0.03 + poc15 revert agree   hold       8/6      229  28.4%    0.27   +0.008   -0.001   +0.020   -0.029
  oracle>0.03                        hold       12/10/8/6/4/2/1.5   3423  55.1%    0.53   +0.006   -0.003   +0.015   -0.039
  poc15 follow z>0.5                 hold       4/2/1.5    927  72.5%    0.71   +0.005   +0.022   -0.010   -0.030
  oracle>0.10                        scalp +20% 12/10    145  83.4%    0.61   +0.003   -0.006   +0.009     +nan
  poc15 follow z>0.5                 scalp +20% 4/2/1.5    927  82.4%    0.71   +0.000   +0.003   -0.003     +nan
  poc15 follow z>2.0                 scalp +20% 8/6      128  91.4%    0.89   -0.001   +0.048   -0.045     +nan
  oracle>0.06                        scalp +20% 12/10    543  81.8%    0.58   -0.001   -0.021   +0.014     +nan
  poc15 revert z>2.0                 hold       12/10    222  26.6%    0.26   -0.002   +0.006   -0.011   -0.030
  oracle>0.03 + poc15 revert agree   hold       12/10/8/6/4/2/1.5    664  26.5%    0.26   -0.002   +0.005   -0.011   -0.023
  oracle>0.10                        scalp +20% 12/10/8/6/4/2/1.5    476  72.9%    0.48   -0.002   -0.001   -0.003     +nan
  poc15 above/below target           hold       12/10/8/6/4/2/1.5   2490  66.1%    0.65   -0.003   -0.025   +0.019   -0.027
  poc60 follow z>2.0                 hold       12/10    840  60.6%    0.59   -0.003   +0.006   -0.013   -0.034
  oracle>0.03                        hold       8/6     1116  59.2%    0.58   -0.003   -0.024   +0.014   -0.028
  poc60 revert z>2.0                 hold       4/2/1.5    433  39.7%    0.39   -0.004   -0.021   +0.014   -0.022
  poc15 follow z>1.0                 hold       8/6      728  82.3%    0.82   -0.004   +0.001   -0.009   -0.018
  poc60 above/below target           hold       4/2/1.5   1251  55.8%    0.55   -0.005   -0.008   -0.001   -0.022
  poc60 follow z>2.0                 hold       8/6      717  65.3%    0.65   -0.005   -0.002   -0.007   -0.023
  poc15 above/below target           scalp +20% 4/2/1.5   1007  81.6%    0.67   -0.005   -0.020   +0.009     +nan
  poc15 follow z>0.5                 scalp +10c 4/2/1.5    927  81.0%    0.71   -0.005   -0.009   -0.001     +nan
  poc15 revert z>2.0                 hold       12/10/8/6/4/2/1.5    394  20.3%    0.20   -0.005   -0.013   +0.004   -0.018

280 rules/exits/time-groups tested. CANDIDATES (edge > 0 overall AND both halves, 120+ moments): 8
  oracle>0.10                        hold       left 12/10    n 145 edge +0.043 halves +0.037 / +0.047
  oracle>0.10                        hold       left 12/10/8/6/4/2/1.5 n 476 edge +0.033 halves +0.037 / +0.030
  oracle>0.06                        hold       left 12/10    n 543 edge +0.028 halves +0.025 / +0.031
  oracle>0.10                        hold       left 4/2/1.5  n 217 edge +0.022 halves +0.037 / +0.012
  oracle>0.06                        hold       left 12/10/8/6/4/2/1.5 n 1517 edge +0.012 halves +0.005 / +0.019
  oracle>0.06                        hold       left 4/2/1.5  n 530 edge +0.012 halves +0.019 / +0.006
  oracle>0.03                        hold       left 4/2/1.5  n 1066 edge +0.010 halves +0.014 / +0.006
  poc15 above/below target           hold       left 12/10    n 673 edge +0.010 halves +0.008 / +0.012
SHUFFLE CHECK (features shuffled between rounds, 4 rule/exit combos x 8 runs): 0.00 'candidates' per run by luck.

CALIBRATION at 4 and 2.5 minutes left: oracle chance vs how often UP really won, and what Kalshi's YES ask implied
  oracle 0-10%: n 357, UP won 5.9%, oracle said 4.8%, Kalshi ask 6.1%
  oracle 10-30%: n 347, UP won 13.5%, oracle said 18.9%, Kalshi ask 17.6%
  oracle 30-50%: n 241, UP won 44.0%, oracle said 39.2%, Kalshi ask 38.2%
  oracle 50-70%: n 239, UP won 56.5%, oracle said 60.7%, Kalshi ask 61.9%
  oracle 70-90%: n 389, UP won 83.8%, oracle said 81.3%, Kalshi ask 83.0%
  oracle 90-100%: n 246, UP won 95.1%, oracle said 95.5%, Kalshi ask 94.0%
```
