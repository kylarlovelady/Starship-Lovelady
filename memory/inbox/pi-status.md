# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 3 hours, 42 minutes; temp 47.7'C; throttled flags 0x0 (0x0 is clean); memory 21%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: d7cc0c4 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 3 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (52 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 14:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 53 of the last 96 rounds were settled by Kalshi and logged
      OK    +1 new written lessons since the last check (1936 total)
      OK    entry_stats.json updated 0 min ago
      OK    exit_rules.json updated 17 min ago
      OK    patterns.json updated 15 min ago
      OK    learn_report.json updated 20 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +521.91 over 1451 rounds, wins 14%   (-23.96 over +3 rounds since last check)
            v_edge10_s100  +267.92 over 1451 rounds, wins 14%   (-58.28 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1839 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1684 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_take25_flip   -50.93 over   18 rounds, wins 61%   (+26.42 over +3 rounds since last check)
            v_snipe    -140.99 over 1840 rounds, wins 25%   (+0.00 over +3 rounds since last check)
            v_mult25   -201.04 over   18 rounds, wins 61%   (+233.30 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1684 rounds, wins 56%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 1937 rounds, wins 54%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 522.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
