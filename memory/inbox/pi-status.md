# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 3 days, 8 hours, 14 minutes; temp 49.9'C; throttled flags 0x0 (0x0 is clean); memory 54%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 164bbcc 3 minutes ago: Kalshi: time-of-day study, innovator back on (12 max, laggards retired), queue 134
- last notes sync result: no changes added to commit (use "git add" and/or "git commit -a")
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (25 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 12 Dec 19:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 41 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2606 total)
      OK    entry_stats.json updated 1 min ago
      OK    exit_rules.json updated 11 min ago
      OK    patterns.json updated 8 min ago
      OK    learn_report.json updated 101 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2612 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_hold_s5    +0.00 over 2457 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_snipe    -220.30 over 2613 rounds, wins 22%   (+0.00 over +0 rounds since last check)
            v_hold_s10  -380.91 over 2457 rounds, wins 38%   (+0.00 over +0 rounds since last check)
            v_x64216772  -381.46 over 2710 rounds, wins 39%   (+0.00 over +0 rounds since last check)
            v_x60222032  -412.23 over 2675 rounds, wins 39%   (+0.00 over +0 rounds since last check)
            v_x40223631  -453.96 over 2662 rounds, wins 39%   (+0.00 over +0 rounds since last check)
            v_take25_s10  -499.82 over 2457 rounds, wins 45%   (+0.00 over +0 rounds since last check)
            v_one_shot  -569.61 over 2786 rounds, wins 39%   (+0.00 over +0 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 862.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
