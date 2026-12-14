# Commodity 15-minute probe (queue 147, Sun 13 22:34)
```
category Commodities              239 series, 9 are 15-minute
category Financials               1929 series, 30 are 15-minute
category Economics                1026 series, 0 are 15-minute
Traceback (most recent call last):
  File "/home/kylarlovelady/starship/markets/commodity_probe.py", line 68, in <module>
    main()
    ~~~~^^
  File "/home/kylarlovelady/starship/markets/commodity_probe.py", line 21, in main
    for x in d.get("series", []):
             ~~~~~^^^^^^^^^^^^^^
TypeError: 'NoneType' object is not iterable
```
