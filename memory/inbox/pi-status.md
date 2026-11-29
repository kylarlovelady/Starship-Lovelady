# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 17 hours, 12 minutes; temp 41.7'C; throttled flags 0x0 (0x0 is clean); memory 24%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: 693d0ed 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Sun 29 Nov 04:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 3 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 51 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1966 total)
      OK    entry_stats.json updated 8 min ago
      OK    exit_rules.json updated 6 min ago
      OK    patterns.json updated 4 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100 +1169.10 over 1485 rounds, wins 15%   (+413.52 over +3 rounds since last check)
            v_edge10_s100_dd +1064.28 over 1485 rounds, wins 15%   (+203.81 over +3 rounds since last check)
            v_snipe_all    +2.70 over 1873 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 1718 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_take25_flip   -76.66 over   52 rounds, wins 56%   (-17.36 over +3 rounds since last check)
            v_snipe    -107.39 over 1874 rounds, wins 25%   (+1.92 over +3 rounds since last check)
            v_mult40   -120.47 over   28 rounds, wins 46%   (+210.77 over +3 rounds since last check)
            v_mult25   -362.56 over   52 rounds, wins 54%   (+95.47 over +3 rounds since last check)
            v_hold_s10  -380.91 over 1718 rounds, wins 55%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 535.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
