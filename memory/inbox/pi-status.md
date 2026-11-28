# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 2 days, 21 hours, 12 minutes; temp 45.5'C; throttled flags 0x0 (0x0 is clean); memory 23%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 9 days; whisper Up 9 days (healthy); piper Up 9 days (healthy); pihole Up 9 days (healthy); homeassistant Up 9 days

## Sync and schedule
- Pi repo copy at: a4a22c4 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 6 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 08:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 5 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 54 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (1924 total)
      OK    entry_stats.json updated 10 min ago
      OK    exit_rules.json updated 3 min ago
      OK    patterns.json updated 0 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +486.82 over 1435 rounds, wins 14%   (-43.28 over +3 rounds since last check)
            v_edge10_s100   +30.91 over 1435 rounds, wins 14%   (-141.48 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1823 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1668 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_take25_flip   -20.19 over    2 rounds, wins 50%
            v_snipe    -145.95 over 1824 rounds, wins 25%   (+0.00 over +3 rounds since last check)
            v_mult25   -177.15 over    2 rounds, wins 50%   (-177.15 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1668 rounds, wins 56%   (-5.37 over +3 rounds since last check)
            v_x64216772  -381.46 over 1921 rounds, wins 55%   (-10.24 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 515.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
