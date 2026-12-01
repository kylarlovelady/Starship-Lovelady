# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 6 days, 6 hours, 12 minutes; temp 42.2'C; throttled flags 0x0 (0x0 is clean); memory 26%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 13 days; whisper Up 13 days (healthy); piper Up 13 days (healthy); pihole Up 13 days (healthy); homeassistant Up 13 days

## Sync and schedule
- Pi repo copy at: 11cf116 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 01 Dec 17:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 54 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2103 total)
      OK    entry_stats.json updated 4 min ago
      OK    exit_rules.json updated 8 min ago
      OK    patterns.json updated 4 min ago
      OK    learn_report.json updated 17 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2026 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1871 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_snipe    -179.76 over 2027 rounds, wins 25%   (+0.00 over +3 rounds since last check)
            v_take25_flip  -195.05 over  205 rounds, wins 61%   (-60.13 over +3 rounds since last check)
            v_edge10_s100_dd  -217.38 over 1638 rounds, wins 15%   (-34.01 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1871 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 2124 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x60222032  -412.23 over 2089 rounds, wins 50%   (+0.00 over +3 rounds since last check)
            v_x40223631  -453.96 over 2076 rounds, wins 49%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 596.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
