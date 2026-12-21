# Morning brief, Sun 2026-12-20 (written by the daily check, 6:19 am Central)

> **Penny cost watch (2026-12-20 8 pm):** agents have cost about $23.00 est of the $25 stop (about $8.50 a day est, NOT CONFIRMED). The line is passed around 6 am Dec 21. Tell Penny your Claude usage figure; Ledger and Echo could be paused while the Pi is offline to save about $4.80 a day (memory/crew/quartermaster.md).

## What happened since yesterday
- **The Pi has gone quiet.** Its last report to the repo was Sat 6:30 pm Central, about 12 hours ago (normal is every 30 minutes). Last good snapshot: all services running, 46.6 C, disk 14%, up 4 weeks. Cause NOT CONFIRMED: it could be power, Wi-Fi/internet, or the sync job. I cannot reach the Pi from here and did not run anything on it.
- Because of that, nothing new came in overnight: no new Kalshi practice results, no Jarvis numbers, and the queued jobs (218, 219) have no results yet.
- Kalshi practice agent (last seen Sat 6 pm, live trading OFF, practice money only): top wallet v_mom3_100 +$1,043 over 345 rounds (wins only 23%, so lumpy), next +$230 and +$120. Yellow flag, 21st day: only 30 of the last 96 rounds were logged, and the 6 pm check also said the live file was 8 minutes old. Small samples, nothing real at risk.
- Home Jarvis: 0 wake-ups in the last 24 hours at the last report, threshold 0.9. Speed (last 40 chats): average 2.2 s to first words, slowest 5.7 s.
- Phone Jarvis: idle, no errors. No new Jarvis voice notes to file.
- The crew (Ledger, Echo, Muse, Tinker, Penny) kept working overnight from the repo; Ledger and Echo both noted the Pi was silent. Notes are in memory/crew/.

## What is broken or needs a look
- Pi silent for about 12 hours (see above). This is the one to check first.
- Agent spend: Penny estimated about $14.50 spent (est) at about $7.90 a day, so the $25 stop lands around today or tomorrow (Dec 21 to 22). Nothing is paused yet. Penny needs your Claude usage page number and a yes or no on running Ledger every 8 hours and Echo every 12 hours (memory/crew/quartermaster.md).
- Still waiting on you: Kalshi API key (expired Nov 9, 41 days), KDP re-upload of the 4 Process Operator covers (41 days), KDP pink choice (28 days), kitchen screen Pi (39 days).
- ElevenLabs renews around Dec 26: keep or cancel.
- Pi-hole stats stay blank until it gets its password (run tasks/pihole_key.sh once).

## What you need to do (phone friendly)
1. If you are home: look at the Pi (power light, Wi-Fi) and tell me what you see. If it is on, SSH or open the Hub and run: `bash ~/starship/tasks/pi_update.sh`
2. Tell Penny your Claude usage figure and yes/no on the slower crew schedule.
3. Today is buy day for the bedroom and living room hardware: Tinker's list is at the top of memory/buy-list.md. Mic decision there is the plain XVF3800 x4.

## Coming up
- Safety: the F-250 pitman arm needs torquing before you drive it.
- Echo's alarm questions (memory/projects/room-alarms-design.md) are waiting on your answers.

## Next thing Claude works on
Once the Pi is back: read queue 218 and 219 results, diagnose the rounds flag (say "check the rounds flag"), judge the new practice wallets (v_late100, v_early100), then the Kalshi API key with you.
