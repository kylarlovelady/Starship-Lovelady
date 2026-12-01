# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 6 days, 2 hours, 42 minutes; temp 42.8'C; throttled flags 0x0 (0x0 is clean); memory 24%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 13 days; whisper Up 13 days (healthy); piper Up 13 days (healthy); pihole Up 13 days (healthy); homeassistant Up 13 days

## Sync and schedule
- Pi repo copy at: 03bf9db 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 01 Dec 13:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 54 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2093 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 13 min ago
      OK    patterns.json updated 9 min ago
      OK    learn_report.json updated 30 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2016 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1861 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_edge10_s100_dd   -82.27 over 1628 rounds, wins 15%   (+204.66 over +3 rounds since last check)
            v_take25_flip   -98.21 over  195 rounds, wins 62%   (+1.70 over +3 rounds since last check)
            v_snipe    -180.51 over 2017 rounds, wins 25%   (+0.00 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1861 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 2114 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x60222032  -412.23 over 2079 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x40223631  -453.96 over 2066 rounds, wins 50%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 593.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
