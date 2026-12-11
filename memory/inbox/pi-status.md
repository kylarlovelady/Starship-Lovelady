# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 1 day, 9 hours, 12 minutes; temp 44.4'C; throttled flags 0x0 (0x0 is clean); memory 25%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 3b840e4 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 2 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Thu 10 Dec 20:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 7 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 38 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2523 total)
      OK    entry_stats.json updated 12 min ago
      OK    exit_rules.json updated 0 min ago
      OK    patterns.json updated 22 min ago
      OK    learn_report.json updated 21 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2516 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 2361 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_snipe    -227.88 over 2517 rounds, wins 22%   (+14.83 over +3 rounds since last check)
            v_hold_s10  -380.91 over 2361 rounds, wins 40%   (+0.00 over +3 rounds since last check)
            v_x64216772  -381.46 over 2614 rounds, wins 40%   (+0.00 over +3 rounds since last check)
            v_x60222032  -412.23 over 2579 rounds, wins 40%   (+0.00 over +3 rounds since last check)
            v_x40223631  -453.96 over 2566 rounds, wins 40%   (+0.00 over +3 rounds since last check)
            v_take25_s10  -499.82 over 2361 rounds, wins 47%   (+0.00 over +3 rounds since last check)
            v_one_shot  -569.61 over 2690 rounds, wins 40%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 815.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
