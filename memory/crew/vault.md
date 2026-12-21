# Vault (agent spending meter)
STATUS: RUNNING (trial Dec 19 to Dec 26, 2026; cutoff $25 then PAUSED and ask Kylar)
Spent so far (Kylar-reported or Penny estimate): about $23.00 est as of 2026-12-20 20:11 Central (NOT CONFIRMED; Kylar's usage page figure would replace it). EST CROSSES $25 AROUND 6 AM CENTRAL DEC 21, BEFORE PENNY'S NEXT RUN (Dec 21 8:11 pm). Captain's 6:17 am daily check: re-add the changelog run counts, and if the est is $25 or more, set STATUS: PAUSED and disable Ledger, Echo, Muse, Tinker and Penny with update_trigger (never the daily check)
2026-12-21 06:19 daily check: est about $25.40 (run counts from changelog: Ledger 14, Echo 10). Over the $25 line, but NOT PAUSED by the daily check because disabling other scheduled tasks was not in its instructions; Kylar was asked in the brief ("pause the crew"). Real cost NOT CONFIRMED.
How Penny estimates: counts finished runs per agent from the scheduler, times a typical cost per run measured against Kylar's Claude usage page when he gives a figure. Estimates are marked "est".
| date | agent runs | est spend | reported spend | note |
|---|---|---|---|---|
| 2026-12-19 20:15 | Ledger 5, Echo 5, Muse 3, Tinker 5, Penny 1, daily check 1 (counted from changelog run numbers; the scheduler list shows only each agent's last run, so it undercounts manual test fires) | $14.50 est | not given | Per-run guesses (est): Ledger 0.40, Echo 0.60, Muse 0.80, Tinker 1.20, Penny 0.50, daily 0.60. Under the $25 cutoff, no pause. |
| 2026-12-20 20:11 | Since Dec 19: Ledger 11 (runs 1-11), Echo 9, Muse 4, Tinker 6, Penny 2, daily check 2, Kalshi scout 1 (counted from changelog run numbers; list_triggers shows only each task's last run) | $23.00 est | not given | Per-run guesses (est) unchanged: Ledger 0.40, Echo 0.60, Muse 0.80, Tinker 1.20, Penny 0.50, daily 0.60, scout 0.60 (new, est). Captain chats and voice calls are NOT counted. Under $25, no pause. |

## Projection (est, 2026-12-19)
Scheduled load per day: Ledger 6 runs, Echo 4, Muse 1, Tinker 1, Penny 1, daily check 1, about $7.90 a day est, so about $237 a month est if nothing changes. At that pace the $25 cutoff is reached around Dec 21 to 22, before the trial ends Dec 26. Real cost is NOT CONFIRMED until Kylar reads his Claude usage page (Settings, Usage) and tells Penny the number.

## Projection (est, 2026-12-20 20:11)
Last 24 h: $14.50 to $23.00 = about $8.50 a day est, so about $255 a month est (Kylar's usage figure would replace this). Scheduled load: Ledger 6 runs a day, Echo 4, Muse 1, Tinker 1, Penny 1, daily check 1, scout 1 a week. Run order ahead: Ledger 8:15 pm (23.40), Echo 12:20 am (24.00), Ledger 12:15 am (24.40), Ledger 4:15 am (24.80), daily check 6:17 am (25.40). So the $25 line is passed around 6 am Dec 21 and Penny's own next audit is not until 8:11 pm, which would be about $31 est. Not paused by Penny because the figure is $23.00, under the cutoff. Real cost NOT CONFIRMED until Kylar reads Settings, Usage.
