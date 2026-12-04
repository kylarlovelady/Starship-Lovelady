# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 2 weeks, 1 day, 6 hours, 42 minutes; temp 45.5'C; throttled flags 0x0 (0x0 is clean); memory 26%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 2 weeks; whisper Up 2 weeks (healthy); piper Up 2 weeks (healthy); pihole Up 2 weeks (healthy); homeassistant Up 2 weeks

## Sync and schedule
- Pi repo copy at: dcc5d77 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 5 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Thu 03 Dec 17:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 45 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2201 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 14 min ago
      OK    patterns.json updated 10 min ago
      OK    learn_report.json updated 31 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2141 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1986 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_take25_flip   -57.03 over  320 rounds, wins 63%   (+17.87 over +3 rounds since last check)
            v_snipe    -137.15 over 2142 rounds, wins 25%   (-10.42 over +3 rounds since last check)
            v_edge10_s100_dd  -285.86 over 1753 rounds, wins 15%   (-153.23 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1986 rounds, wins 47%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 2239 rounds, wins 47%   (+0.00 over +3 rounds since last check)
            v_x60222032  -412.23 over 2204 rounds, wins 47%   (+0.00 over +3 rounds since last check)
            v_x40223631  -453.96 over 2191 rounds, wins 47%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 645.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
