# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 2 days, 19 hours, 12 minutes; temp 46.6'C; throttled flags 0x0 (0x0 is clean); memory 28%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 23a9be5 12 minutes ago: Daily check 2026-12-12: brief, projects, changelog
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 12 Dec 06:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 42 of the last 96 rounds were settled by Kalshi and logged
      OK    +1 new written lessons since the last check (2582 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 12 min ago
      OK    patterns.json updated 9 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2585 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 2430 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_snipe    -215.85 over 2586 rounds, wins 22%   (+0.00 over +2 rounds since last check)
            v_hold_s10  -380.91 over 2430 rounds, wins 39%   (+0.00 over +2 rounds since last check)
            v_x64216772  -381.46 over 2683 rounds, wins 39%   (+0.00 over +2 rounds since last check)
            v_x60222032  -412.23 over 2648 rounds, wins 39%   (+0.00 over +2 rounds since last check)
            v_x40223631  -453.96 over 2635 rounds, wins 39%   (+0.00 over +2 rounds since last check)
            v_take25_s10  -499.82 over 2430 rounds, wins 46%   (+0.00 over +2 rounds since last check)
            v_one_shot  -569.61 over 2759 rounds, wins 39%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 849.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
