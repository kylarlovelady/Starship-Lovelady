# Oracle + POC study (queue 187, Tue 15 14:25)
```
ORACLE + POC STUDY: 7762 round-moments from 1320 rounds, last 14 days (practice, fees in).

Edge = profit per contract (dollars) after ask + fees. 1st/2nd half = first and second half of the period. FLIP = the same rule on the other side, held.
  rule                               exit       left       n   win%  avg px     edge      1st      2nd     FLIP
  oracle>0.15                        hold       4/2/1.5    382  64.1%    0.40   +0.224   +0.240   +0.210   -0.259
  oracle>0.15                        hold       12/10/8/6/4/2/1.5    732  65.6%    0.46   +0.186   +0.192   +0.180   -0.224
  oracle>0.10                        hold       4/2/1.5    692  63.0%    0.44   +0.181   +0.167   +0.194   -0.216
  oracle>0.15                        hold       8/6      182  67.6%    0.48   +0.179   +0.202   +0.160   -0.218
  oracle>0.15                        scalp +10c 4/2/1.5    382  88.2%    0.40   +0.170   +0.183   +0.161     +nan
  oracle>0.15                        scalp +20% 4/2/1.5    382  92.1%    0.40   +0.170   +0.176   +0.165     +nan
  oracle>0.15                        scalp +5c  4/2/1.5    382  91.6%    0.40   +0.165   +0.175   +0.157     +nan
  oracle>0.10                        hold       12/10/8/6/4/2/1.5   1727  66.0%    0.50   +0.142   +0.139   +0.145   -0.180
  oracle>0.15                        scalp +20% 12/10/8/6/4/2/1.5    732  92.6%    0.46   +0.138   +0.140   +0.136     +nan
  oracle>0.15                        scalp +10c 12/10/8/6/4/2/1.5    732  90.7%    0.46   +0.136   +0.141   +0.132     +nan
  oracle>0.10                        scalp +10c 4/2/1.5    692  84.1%    0.44   +0.135   +0.131   +0.139     +nan
  oracle>0.10                        scalp +20% 4/2/1.5    692  88.2%    0.44   +0.132   +0.129   +0.136     +nan
  oracle>0.15                        scalp +5c  12/10/8/6/4/2/1.5    732  93.9%    0.46   +0.130   +0.137   +0.123     +nan
  oracle>0.06                        hold       4/2/1.5   1115  60.9%    0.47   +0.128   +0.107   +0.148   -0.161
  oracle>0.10                        hold       8/6      507  67.9%    0.54   +0.128   +0.136   +0.120   -0.166
  oracle>0.10                        scalp +5c  4/2/1.5    692  88.0%    0.44   +0.124   +0.121   +0.127     +nan
  oracle>0.15                        scalp +10c 8/6      182  94.0%    0.48   +0.123   +0.124   +0.123     +nan
  oracle>0.15                        scalp +20% 8/6      182  94.0%    0.48   +0.123   +0.121   +0.124     +nan
  oracle>0.15                        scalp +5c  8/6      182  96.2%    0.48   +0.112   +0.121   +0.105     +nan
  oracle>0.15                        hold       12/10    168  66.7%    0.54   +0.108   +0.074   +0.135   -0.149
  oracle>0.10                        hold       12/10    528  68.0%    0.56   +0.105   +0.105   +0.105   -0.146
  oracle>0.10                        scalp +20% 12/10/8/6/4/2/1.5   1727  89.3%    0.50   +0.098   +0.094   +0.101     +nan
  oracle>0.10                        scalp +10c 12/10/8/6/4/2/1.5   1727  87.8%    0.50   +0.097   +0.095   +0.099     +nan
  oracle>0.06                        hold       12/10/8/6/4/2/1.5   3196  63.3%    0.52   +0.095   +0.088   +0.101   -0.131
  oracle>0.06                        scalp +10c 4/2/1.5   1115  78.9%    0.47   +0.093   +0.084   +0.102     +nan
  oracle>0.06                        scalp +20% 4/2/1.5   1115  84.1%    0.47   +0.092   +0.085   +0.099     +nan
  oracle>0.06                        hold       8/6     1023  66.0%    0.55   +0.091   +0.091   +0.092   -0.128
  oracle>0.06                        scalp +5c  4/2/1.5   1115  83.9%    0.47   +0.089   +0.083   +0.094     +nan
  oracle>0.03                        hold       4/2/1.5   1647  61.0%    0.51   +0.088   +0.068   +0.107   -0.118
  oracle>0.10                        scalp +5c  12/10/8/6/4/2/1.5   1727  91.7%    0.50   +0.087   +0.087   +0.086     +nan

312 rules/exits/time-groups tested. CANDIDATES (edge > 0 overall AND both halves, 120+ moments): 111
  oracle>0.15                        hold       left 4/2/1.5  n 382 edge +0.224 halves +0.240 / +0.210
  oracle>0.15                        hold       left 12/10/8/6/4/2/1.5 n 732 edge +0.186 halves +0.192 / +0.180
  oracle>0.10                        hold       left 4/2/1.5  n 692 edge +0.181 halves +0.167 / +0.194
  oracle>0.15                        hold       left 8/6      n 182 edge +0.179 halves +0.202 / +0.160
  oracle>0.15                        scalp +10c left 4/2/1.5  n 382 edge +0.170 halves +0.183 / +0.161
  oracle>0.15                        scalp +20% left 4/2/1.5  n 382 edge +0.170 halves +0.176 / +0.165
  oracle>0.15                        scalp +5c  left 4/2/1.5  n 382 edge +0.165 halves +0.175 / +0.157
  oracle>0.10                        hold       left 12/10/8/6/4/2/1.5 n 1727 edge +0.142 halves +0.139 / +0.145
  oracle>0.15                        scalp +20% left 12/10/8/6/4/2/1.5 n 732 edge +0.138 halves +0.140 / +0.136
  oracle>0.15                        scalp +10c left 12/10/8/6/4/2/1.5 n 732 edge +0.136 halves +0.141 / +0.132
  oracle>0.10                        scalp +10c left 4/2/1.5  n 692 edge +0.135 halves +0.131 / +0.139
  oracle>0.10                        scalp +20% left 4/2/1.5  n 692 edge +0.132 halves +0.129 / +0.136
  oracle>0.15                        scalp +5c  left 12/10/8/6/4/2/1.5 n 732 edge +0.130 halves +0.137 / +0.123
  oracle>0.06                        hold       left 4/2/1.5  n 1115 edge +0.128 halves +0.107 / +0.148
  oracle>0.10                        hold       left 8/6      n 507 edge +0.128 halves +0.136 / +0.120
SHUFFLE CHECK (features shuffled between rounds, 4 rule/exit combos x 8 runs): 0.12 'candidates' per run by luck.

CALIBRATION at 4 and 2.5 minutes left: oracle chance vs how often UP really won, and what Kalshi's YES ask implied
  oracle 0-10%: n 414, UP won 5.1%, oracle said 4.3%, Kalshi ask 8.3%
  oracle 10-30%: n 339, UP won 13.6%, oracle said 19.1%, Kalshi ask 21.4%
  oracle 30-50%: n 241, UP won 44.0%, oracle said 39.2%, Kalshi ask 39.2%
  oracle 50-70%: n 240, UP won 56.7%, oracle said 60.7%, Kalshi ask 60.8%
  oracle 70-90%: n 386, UP won 83.7%, oracle said 81.3%, Kalshi ask 79.0%
  oracle 90-100%: n 315, UP won 96.2%, oracle said 96.0%, Kalshi ask 92.3%
```
