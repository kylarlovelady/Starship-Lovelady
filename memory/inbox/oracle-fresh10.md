# Oracle study, fresh quotes, delay 10 s (Tue 15 14:39)
```
ORACLE + POC STUDY: 7488 round-moments from 1319 rounds, last 14 days (practice, fees in).

Edge = profit per contract (dollars) after ask + fees. 1st/2nd half = first and second half of the period. FLIP = the same rule on the other side, held.
  rule                               exit       left       n   win%  avg px     edge      1st      2nd     FLIP
  oracle>0.10                        hold       12/10    145  66.2%    0.61   +0.043   +0.033   +0.050   -0.080
  oracle>0.10                        hold       12/10/8/6/4/2/1.5    496  50.6%    0.46   +0.031   +0.019   +0.040   -0.063
  oracle>0.06                        hold       12/10    544  62.1%    0.58   +0.027   +0.021   +0.031   -0.064
  oracle>0.10                        hold       4/2/1.5    234  35.5%    0.32   +0.022   +0.007   +0.033   -0.052
  oracle>0.03                        hold       12/10   1244  60.5%    0.58   +0.011   -0.002   +0.023   -0.049
  oracle>0.06                        hold       12/10/8/6/4/2/1.5   1558  51.9%    0.50   +0.011   -0.002   +0.022   -0.043
  poc15 follow z>0.5                 hold       4/2/1.5    986  73.6%    0.72   +0.010   +0.031   -0.009   -0.035
  oracle>0.03                        hold       4/2/1.5   1136  42.9%    0.41   +0.010   +0.004   +0.016   -0.038
  oracle>0.06                        hold       4/2/1.5    564  37.6%    0.36   +0.010   +0.006   +0.015   -0.039
  oracle>0.03                        hold       12/10/8/6/4/2/1.5   3509  54.3%    0.52   +0.007   -0.007   +0.019   -0.039
  oracle>0.03 + poc15 revert agree   hold       8/6      233  27.9%    0.26   +0.006   -0.004   +0.022   -0.032
  poc15 follow z>2.0                 hold       8/6      136  90.4%    0.89   +0.006   +0.053   -0.039   -0.022
  poc15 above/below target           hold       12/10    674  59.5%    0.58   +0.006   +0.003   +0.009   -0.043
  oracle>0.06                        scalp +20% 12/10    544  81.8%    0.58   +0.001   -0.022   +0.019     +nan
  poc15 follow z>0.5                 scalp +20% 4/2/1.5    986  84.2%    0.72   +0.001   +0.003   -0.001     +nan
  poc15 follow z>1.0                 hold       8/6      750  82.7%    0.82   -0.001   +0.007   -0.010   -0.022
  oracle>0.03                        hold       8/6     1129  59.0%    0.58   -0.002   -0.024   +0.017   -0.030
  poc60 follow z>2.0                 hold       12/10    840  60.6%    0.59   -0.002   +0.005   -0.010   -0.035
  poc15 follow z>0.5                 scalp +10c 4/2/1.5    986  82.0%    0.72   -0.004   -0.007   -0.000     +nan
  poc15 revert z>2.0                 hold       12/10    223  26.5%    0.26   -0.004   +0.006   -0.016   -0.028
  poc15 follow z>0.5                 hold       12/10/8/6/4/2/1.5   3900  73.0%    0.72   -0.004   +0.000   -0.008   -0.027
  poc15 above/below target           hold       8/6      823  70.7%    0.70   -0.005   -0.046   +0.036   -0.025
  poc60 follow z>2.0                 hold       8/6      732  65.6%    0.65   -0.005   -0.001   -0.010   -0.025
  poc15 above/below target           hold       12/10/8/6/4/2/1.5   2558  66.7%    0.66   -0.005   -0.026   +0.015   -0.025
  oracle>0.03 + poc15 revert agree   hold       12/10/8/6/4/2/1.5    688  25.6%    0.25   -0.006   -0.002   -0.010   -0.021
  poc15 follow z>2.0                 scalp +20% 8/6      136  91.2%    0.89   -0.006   +0.050   -0.058     +nan
  oracle>0.03                        scalp +20% 12/10   1244  82.0%    0.58   -0.006   -0.016   +0.004     +nan
  poc60 follow z>0.5                 hold       4/2/1.5   1356  65.9%    0.66   -0.006   -0.004   -0.008   -0.020
  oracle>0.10                        scalp +20% 12/10    145  82.1%    0.61   -0.006   -0.011   -0.002     +nan
  poc60 above/below target           hold       4/2/1.5   1330  56.2%    0.56   -0.006   -0.010   -0.003   -0.021

284 rules/exits/time-groups tested. CANDIDATES (edge > 0 overall AND both halves, 120+ moments): 7
  oracle>0.10                        hold       left 12/10    n 145 edge +0.043 halves +0.033 / +0.050
  oracle>0.10                        hold       left 12/10/8/6/4/2/1.5 n 496 edge +0.031 halves +0.019 / +0.040
  oracle>0.06                        hold       left 12/10    n 544 edge +0.027 halves +0.021 / +0.031
  oracle>0.10                        hold       left 4/2/1.5  n 234 edge +0.022 halves +0.007 / +0.033
  oracle>0.03                        hold       left 4/2/1.5  n 1136 edge +0.010 halves +0.004 / +0.016
  oracle>0.06                        hold       left 4/2/1.5  n 564 edge +0.010 halves +0.006 / +0.015
  poc15 above/below target           hold       left 12/10    n 674 edge +0.006 halves +0.003 / +0.009
SHUFFLE CHECK (features shuffled between rounds, 4 rule/exit combos x 8 runs): 0.12 'candidates' per run by luck.

CALIBRATION at 4 and 2.5 minutes left: oracle chance vs how often UP really won, and what Kalshi's YES ask implied
  oracle 0-10%: n 357, UP won 5.9%, oracle said 4.8%, Kalshi ask 6.1%
  oracle 10-30%: n 347, UP won 13.5%, oracle said 18.9%, Kalshi ask 17.6%
  oracle 30-50%: n 241, UP won 44.0%, oracle said 39.2%, Kalshi ask 38.2%
  oracle 50-70%: n 239, UP won 56.5%, oracle said 60.7%, Kalshi ask 61.9%
  oracle 70-90%: n 389, UP won 83.8%, oracle said 81.3%, Kalshi ask 83.0%
  oracle 90-100%: n 246, UP won 95.1%, oracle said 95.5%, Kalshi ask 94.0%
```
