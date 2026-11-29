# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 11 hours, 42 minutes; temp 43.9'C; throttled flags 0x0 (0x0 is clean); memory 23%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: e807759 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 22:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 53 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1954 total)
      OK    entry_stats.json updated 2 min ago
      OK    exit_rules.json updated 15 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 2 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +698.28 over 1470 rounds, wins 15%   (+0.00 over +3 rounds since last check)
            v_edge10_s100  +609.23 over 1470 rounds, wins 15%   (+0.00 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1858 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1703 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_mult40     -9.95 over   13 rounds, wins 46%   (-62.56 over +3 rounds since last check)
            v_take25_flip   -97.38 over   37 rounds, wins 54%   (+4.39 over +3 rounds since last check)
            v_snipe    -137.42 over 1859 rounds, wins 25%   (+0.65 over +3 rounds since last check)
            v_mult25   -312.38 over   37 rounds, wins 54%   (-43.54 over +3 rounds since last check)
            v_mult25_stop40  -341.76 over   13 rounds, wins 31%   (+78.70 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 530.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
