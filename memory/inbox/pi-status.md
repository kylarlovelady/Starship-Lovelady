# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 3 days, 10 hours, 12 minutes; temp 49.4'C; throttled flags 0x0 (0x0 is clean); memory 35%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 10 days; whisper Up 10 days (healthy); piper Up 10 days (healthy); pihole Up 10 days (healthy); homeassistant Up 10 days

## Sync and schedule
- Pi repo copy at: 24db452 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 6 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 21:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 6 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 52 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1952 total)
      OK    entry_stats.json updated 11 min ago
      OK    exit_rules.json updated 4 min ago
      OK    patterns.json updated 1 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +698.28 over 1467 rounds, wins 15%   (+183.79 over +2 rounds since last check)
            v_edge10_s100  +609.23 over 1467 rounds, wins 15%   (+299.29 over +2 rounds since last check)
            v_mult40    +52.61 over   10 rounds, wins 50%   (+231.01 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1855 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1700 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_take25_flip  -101.77 over   34 rounds, wins 53%   (+15.18 over +2 rounds since last check)
            v_snipe    -138.07 over 1856 rounds, wins 25%   (+10.53 over +2 rounds since last check)
            v_mult25   -268.84 over   34 rounds, wins 56%   (+144.25 over +2 rounds since last check)
            v_hold_s10  -380.91 over 1700 rounds, wins 55%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 528.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
