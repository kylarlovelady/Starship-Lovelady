# Morning brief, Wed 2026-12-16 (written by the daily check)

## What happened since yesterday
- The Pi is healthy: every service running, 42 C, disk 14% full, nothing failed. Notes sync is working (last copy 30 minutes old). Up almost 4 weeks, no restart.
- Kalshi practice agent: running, live trading OFF, practice money only. Data files are fresh. Best practice wallet is +$249 over 192 rounds (33% wins); four others are +$43 to +$144. Still small samples, so not proven. Nothing real is at risk.
- Yesterday afternoon's research found a flaw in the study data (the saved Kalshi price could be up to 45 seconds old). The live practice agent is not affected. With fresh prices the best lead is only about 3 to 5 cents per contract, so nothing passes yet.
- Yellow flag, 17th day in a row: only 48 of the last 96 rounds were settled and logged. Cause still not found. I did not run anything on the Pi. Say "check the rounds flag" and I will queue a look-only job.
- Home Jarvis: the mic is now unmuted and the wake bar is 0.9. 16 wake-ups in 24 hours: 13 empty, 3 real commands. I will watch whether the empties drop.
- Phone Jarvis: idle, no errors. No new Jarvis voice notes to file.
- The daily Kalshi digest is still empty. Not urgent.

## What is broken or needs a look
- Nothing is down.
- Kalshi API key expired Nov 9, still not renewed (37 days). The practice agent does not need it; the real-fills file does.
- KDP re-upload of the 4 Process Operator covers and interior has waited on you 37 days (files: memory/inbox/kdp-ready).
- KDP pink choice (cotton candy or bubblegum) has waited 24 days.
- Kitchen screen Pi quiet since Nov 11 (35 days, waiting on you at home).
- ElevenLabs renews again around Dec 26; decide keep or cancel before then.
- Pi-hole stats stay blank until it gets its password.

## What you need to do (phone friendly)
1. Tell me which pink: cotton candy or bubblegum.
2. When you have a few minutes, say "start Kalshi key" and I will walk you through it one step at a time. Or say "check the rounds flag".
(Later, on the Pi: bash ~/starship/tasks/pihole_key.sh)

## Coming up
- Safety: the F-250 pitman arm needs torquing before you drive it.

## Next thing Claude works on
Diagnose the rounds flag once you say go; lock the pink and finish the KDP upload files; re-run the tape study with fresh prices around Dec 19; read the candle and time-of-day wallets; then the Kalshi API key with you.
