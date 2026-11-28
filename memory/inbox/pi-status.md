# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 5 hours, 1 minute; temp 45.0'C; throttled flags 0x0 (0x0 is clean); memory 19%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: e8fe9dd 3 minutes ago: Kalshi: practice wallets v_mult25_stop40, v_mult40, v_mult40_stop40; queue 131
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (12 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 16:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 52 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1941 total)
      OK    entry_stats.json updated 1 min ago
      OK    exit_rules.json updated 20 min ago
      OK    patterns.json updated 18 min ago
      OK    learn_report.json updated 1 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +521.57 over 1456 rounds, wins 14%   (-10.39 over +2 rounds since last check)
            v_edge10_s100  +267.76 over 1456 rounds, wins 14%   (-41.86 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1844 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1689 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_take25_flip  -107.69 over   23 rounds, wins 52%   (-49.79 over +2 rounds since last check)
            v_snipe    -140.99 over 1845 rounds, wins 25%   (+0.00 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1689 rounds, wins 56%   (+0.00 over +2 rounds since last check)
            v_x64216772  -381.46 over 1942 rounds, wins 54%   (+0.00 over +2 rounds since last check)
            v_x60222032  -412.23 over 1907 rounds, wins 54%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 523.7 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
