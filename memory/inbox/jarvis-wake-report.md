# Home Jarvis wake-up report (auto, audio stats only)

Updated Sat 10:30. Wake word threshold now: 0.9. Mic muted now: False.

Last 24 h: **1** wake-ups: 1 empty, 0 probably us talking, 0 real commands. Last 7 days: 19 wake-ups, 16 false.

| hour | empty | talk | command |
|---|---|---|---|
| 09:00 | 2 | 0 | 0 |
| 10:00 | 9 | 0 | 2 |
| 14:00 | 3 | 0 | 1 |
| 16:00 | 1 | 0 | 0 |
| 22:00 | 1 | 0 | 0 |

## Recent tuning changes
- Sat 23:07: 0.7 -> 0.8 (14 of 21 wake-ups in 7 days were false (6 at 2-4 AM when nobody was talking))
- Tue 10:34: 0.8 -> 0.9 (TV on, nobody talking: 10:25 false wake-up and it even answered)
- Tue 10:43: 0.9 -> 0.9 + hey_jarvis only + trigger-level 3 (Kylar: only Hey Jarvis; TV false triggers)
