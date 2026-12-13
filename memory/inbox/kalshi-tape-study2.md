# Kalshi tape + candle study (queue 137, Sat 12 19:58, practice money only)
```
tick files: 41
3.7G	total
TAPE + CANDLE STUDY: 3827 round-moments from 1289 rounds, last 14 days. Merged-exchange tape signals exist only since the recorder update (2026-12-12), so they have fewer rows.

Edge = average profit per contract (dollars) after the Kalshi ask and fee, buying the side the signal points to, one buy per round-moment. OPPOSITE = same rule on the other side.
  signal                thr      n   win%  avg px     edge  1st half  2nd half  OPPOSITE
  boll_fade            0.10   3424  32.8%    0.34   -0.030    -0.026    -0.035    -0.006
  boll_fade            0.20   3094  31.5%    0.33   -0.030    -0.024    -0.036    -0.006
  boll_fade            0.35   2586  29.2%    0.31   -0.032    -0.026    -0.037    -0.003
  boll_fade            0.50   2023  26.4%    0.29   -0.038    -0.034    -0.042    +0.004
  engulf               0.10    677  58.3%    0.54   +0.028    +0.032    +0.024    -0.066
  engulf               0.20    677  58.3%    0.54   +0.028    +0.032    +0.024    -0.066
  engulf               0.35    677  58.3%    0.54   +0.028    +0.032    +0.024    -0.066
  engulf               0.50    677  58.3%    0.54   +0.028    +0.032    +0.024    -0.066
  flow180              0.10   3017  53.5%    0.54   -0.023    -0.020    -0.026    -0.014
  flow180              0.20   2225  53.7%    0.55   -0.023    -0.022    -0.023    -0.014
  flow180              0.35   1253  54.8%    0.56   -0.026    -0.032    -0.019    -0.012
  flow180              0.50    575  55.0%    0.56   -0.020    -0.043    +0.006    -0.018
  flow60               0.10   3194  52.2%    0.52   -0.014    -0.009    -0.018    -0.024
  flow60               0.20   2557  52.7%    0.52   -0.010    -0.010    -0.011    -0.027
  flow60               0.35   1682  53.9%    0.53   -0.001    -0.001    -0.001    -0.036
  flow60               0.50   1017  55.2%    0.53   +0.009    -0.007    +0.026    -0.047
  liq180               0.10    371  71.7%    0.73   -0.026    -0.029    -0.020    -0.004
  liq180               0.20    371  71.7%    0.73   -0.026    -0.029    -0.020    -0.004
  liq180               0.35    370  71.9%    0.73   -0.026    -0.029    -0.020    -0.004
  liq180               0.50    369  72.1%    0.74   -0.026    -0.029    -0.020    -0.004
  liq60                0.10    237  72.6%    0.74   -0.027    -0.030    -0.020    -0.003
  liq60                0.20    237  72.6%    0.74   -0.027    -0.030    -0.020    -0.003
  liq60                0.35    236  72.9%    0.74   -0.027    -0.030    -0.020    -0.004
  liq60                0.50    236  72.9%    0.74   -0.027    -0.030    -0.020    -0.004
  mom10                0.10   3630  64.4%    0.64   -0.013    -0.017    -0.010    -0.023
  mom10                0.20   3476  64.8%    0.65   -0.015    -0.018    -0.012    -0.022
  mom10                0.35   3252  65.8%    0.66   -0.012    -0.018    -0.007    -0.024
  mom10                0.50   3011  66.9%    0.66   -0.008    -0.017    +0.000    -0.028
  mom3                 0.10   3637  63.5%    0.62   +0.003    -0.003    +0.008    -0.040
  mom3                 0.20   3497  63.8%    0.62   +0.003    -0.001    +0.008    -0.040
  mom3                 0.35   3296  64.9%    0.63   +0.009    +0.006    +0.011    -0.045
  mom3                 0.50   3114  65.4%    0.63   +0.008    +0.004    +0.013    -0.045
  oi_trend             0.10   1427  46.1%    0.48   -0.036    -0.025    -0.049    +0.002
  oi_trend             0.20    846  44.2%    0.48   -0.049    -0.051    -0.046    +0.015
  oi_trend             0.35    469  42.2%    0.47   -0.058    -0.056    -0.060    +0.026
  oi_trend             0.50    305  42.3%    0.46   -0.052    -0.063    -0.032    +0.021
  rsi14_momentum       0.10   2874  62.6%    0.64   -0.026    -0.020    -0.032    -0.010
  rsi14_momentum       0.20   2100  66.5%    0.66   -0.013    -0.012    -0.015    -0.022
  rsi14_momentum       0.35   1089  70.8%    0.71   -0.014    -0.015    -0.013    -0.019
  rsi14_momentum       0.50    468  75.9%    0.76   -0.010    -0.033    +0.013    -0.019

CANDIDATES (edge > 0 overall and in BOTH halves, 80+ round-moments): 6
  engulf              thr 0.50 n 677 edge +0.028 halves +0.032 / +0.024
  engulf              thr 0.35 n 677 edge +0.028 halves +0.032 / +0.024
  engulf              thr 0.20 n 677 edge +0.028 halves +0.032 / +0.024
  engulf              thr 0.10 n 677 edge +0.028 halves +0.032 / +0.024
  mom3                thr 0.35 n 3296 edge +0.009 halves +0.006 / +0.011
  mom3                thr 0.50 n 3114 edge +0.008 halves +0.004 / +0.013
SHUFFLE CHECK: with signals shuffled between rounds, the same filter finds 1.6 candidates per run on average (40 runs). Real: 6. Only a real count clearly above the shuffled one is worth a forward test.
cached days: 13
```
