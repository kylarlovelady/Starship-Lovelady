# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 5 days, 5 hours, 12 minutes; temp 45.5'C; throttled flags 0x0 (0x0 is clean); memory 25%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 12 days; whisper Up 12 days (healthy); piper Up 12 days (healthy); pihole Up 12 days (healthy); homeassistant Up 12 days

## Sync and schedule
- Pi repo copy at: bf121ff 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 30 Nov 16:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 55 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2046 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 24 min ago
      OK    patterns.json updated 21 min ago
      OK    learn_report.json updated 17 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +190.96 over 1577 rounds, wins 15%   (-10.17 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1965 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1810 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_edge10_s100  -118.99 over 1577 rounds, wins 15%   (-41.48 over +2 rounds since last check)
            v_snipe    -165.02 over 1966 rounds, wins 25%   (+0.00 over +2 rounds since last check)
            v_take25_flip  -173.82 over  144 rounds, wins 58%   (-35.23 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1810 rounds, wins 52%   (+0.00 over +2 rounds since last check)
            v_x64216772  -381.46 over 2063 rounds, wins 51%   (+0.00 over +2 rounds since last check)
            v_x60222032  -412.23 over 2028 rounds, wins 51%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 571.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
