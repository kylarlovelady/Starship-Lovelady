# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 4 days, 19 hours, 12 minutes; temp 45.0'C; throttled flags 0x0 (0x0 is clean); memory 34%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 11 days; whisper Up 11 days (healthy); piper Up 11 days (healthy); pihole Up 11 days (healthy); homeassistant Up 11 days

## Sync and schedule
- Pi repo copy at: f4fd43c 11 minutes ago: Daily check 2026-11-30: brief, projects header, changelog
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 30 Nov 06:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 53 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2023 total)
      OK    entry_stats.json updated 2 min ago
      OK    exit_rules.json updated 9 min ago
      OK    patterns.json updated 7 min ago
      OK    learn_report.json updated 2 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +166.21 over 1551 rounds, wins 15%   (+201.49 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1939 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1784 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_edge10_s100   -97.98 over 1551 rounds, wins 15%   (+629.04 over +3 rounds since last check)
            v_snipe    -158.69 over 1940 rounds, wins 25%   (-5.33 over +3 rounds since last check)
            v_take25_flip  -181.11 over  118 rounds, wins 54%   (+10.70 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1784 rounds, wins 53%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 2037 rounds, wins 52%   (+0.00 over +3 rounds since last check)
            v_x60222032  -412.23 over 2002 rounds, wins 52%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 561.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
