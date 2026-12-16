# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 hours, 42 minutes; temp 42.8'C; throttled flags 0x0 (0x0 is clean); memory 38%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 27 hours; openwakeword Up 27 hours; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 27 hours

## Sync and schedule
- Pi repo copy at: 9de7126 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 2 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Wed 16 Dec 13:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 37 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2785 total)
      OK    entry_stats.json updated 2 min ago
      OK    exit_rules.json updated 6 min ago
      OK    patterns.json updated 2 min ago
      OK    learn_report.json updated 19 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +422.83 over  209 rounds, wins 40%   (+23.93 over +3 rounds since last check)
            v_x76521521  +348.09 over  213 rounds, wins 34%   (-24.86 over +3 rounds since last check)
            v_x76521532  +141.87 over  213 rounds, wins 36%   (-24.86 over +3 rounds since last check)
            v_x48507312   +58.21 over  205 rounds, wins 36%   (-24.86 over +3 rounds since last check)
            v_x84517132   +52.26 over  202 rounds, wins 35%   (-24.86 over +3 rounds since last check)
            v_hold_s100_nyam   +17.22 over  215 rounds, wins 1%   (+0.00 over +3 rounds since last check)
            v_snipe_all    +2.70 over 2828 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 2673 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_x56501761   -28.77 over  202 rounds, wins 4%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 953.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
