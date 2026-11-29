# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 7 hours, 42 minutes; temp 42.8'C; throttled flags 0x0 (0x0 is clean); memory 22%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: 347a469 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 18:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 52 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (1946 total)
      OK    entry_stats.json updated 2 min ago
      OK    exit_rules.json updated 11 min ago
      OK    patterns.json updated 9 min ago
      OK    learn_report.json updated 2 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +524.41 over 1461 rounds, wins 14%   (-8.13 over +3 rounds since last check)
            v_edge10_s100  +280.28 over 1461 rounds, wins 14%   (-32.42 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1849 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1694 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_mult40     -3.98 over    4 rounds, wins 50%   (-186.93 over +3 rounds since last check)
            v_take25_flip   -99.37 over   28 rounds, wins 54%   (-20.78 over +3 rounds since last check)
            v_snipe    -149.63 over 1850 rounds, wins 25%   (-8.64 over +3 rounds since last check)
            v_mult25_stop40  -255.47 over    4 rounds, wins 25%   (-162.97 over +3 rounds since last check)
            v_mult25   -277.73 over   28 rounds, wins 57%   (+127.14 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 526.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
