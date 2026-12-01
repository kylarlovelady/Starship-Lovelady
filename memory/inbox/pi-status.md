# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 5 days, 7 hours, 42 minutes; temp 43.9'C; throttled flags 0x0 (0x0 is clean); memory 24%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 12 days; whisper Up 12 days (healthy); piper Up 12 days (healthy); pihole Up 12 days (healthy); homeassistant Up 12 days

## Sync and schedule
- Pi repo copy at: 75d76e1 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (52 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 30 Nov 18:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 2 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 54 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2050 total)
      OK    entry_stats.json updated 7 min ago
      OK    exit_rules.json updated 22 min ago
      OK    patterns.json updated 18 min ago
      OK    learn_report.json updated 31 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +127.26 over 1581 rounds, wins 15%   (-63.70 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1969 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1814 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_take25_flip  -119.02 over  148 rounds, wins 59%   (+11.84 over +2 rounds since last check)
            v_snipe    -175.33 over 1970 rounds, wins 25%   (-10.31 over +2 rounds since last check)
            v_edge10_s100  -218.82 over 1581 rounds, wins 15%   (-99.83 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1814 rounds, wins 52%   (+0.00 over +2 rounds since last check)
            v_x64216772  -381.46 over 2067 rounds, wins 51%   (+0.00 over +2 rounds since last check)
            v_x60222032  -412.23 over 2032 rounds, wins 51%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 574.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
