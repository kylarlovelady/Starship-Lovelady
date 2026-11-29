# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 22 hours, 12 minutes; temp 48.3'C; throttled flags 0x0 (0x0 is clean); memory 34%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: 5da445f 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 2 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Sun 29 Nov 09:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 49 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1976 total)
      OK    entry_stats.json updated 5 min ago
      OK    exit_rules.json updated 5 min ago
      OK    patterns.json updated 3 min ago
      OK    learn_report.json updated 4 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100  +868.55 over 1497 rounds, wins 15%   (-99.88 over +2 rounds since last check)
            v_edge10_s100_dd  +861.92 over 1497 rounds, wins 15%   (-51.22 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1885 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1730 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_take25_flip   -52.87 over   64 rounds, wins 56%   (-6.46 over +2 rounds since last check)
            v_snipe     -95.20 over 1886 rounds, wins 25%   (+0.00 over +2 rounds since last check)
            v_mult40   -363.63 over   40 rounds, wins 42%   (-221.78 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1730 rounds, wins 54%   (+0.00 over +2 rounds since last check)
            v_x64216772  -381.46 over 1983 rounds, wins 53%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 540.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
