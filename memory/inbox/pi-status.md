# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 2 weeks, 2 days, 19 hours, 12 minutes; temp 44.4'C; throttled flags 0x0 (0x0 is clean); memory 29%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 2 weeks; whisper Up 2 weeks (healthy); piper Up 2 weeks (healthy); pihole Up 2 weeks (healthy); homeassistant Up 2 weeks

## Sync and schedule
- Pi repo copy at: 6607589 12 minutes ago: Daily check 2026-12-05: brief, projects, changelog
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 05 Dec 06:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 47 of the last 96 rounds were settled by Kalshi and logged
      OK    +1 new written lessons since the last check (2276 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 23 min ago
      OK    patterns.json updated 20 min ago
      OK    learn_report.json updated 43 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_snipe_all    +2.70 over 2224 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_hold_s5    +0.00 over 2069 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_snipe    -151.19 over 2225 rounds, wins 24%   (+12.94 over +1 rounds since last check)
            v_hold_s10  -380.91 over 2069 rounds, wins 45%   (+0.00 over +1 rounds since last check)
            v_x64216772  -381.46 over 2322 rounds, wins 45%   (+0.00 over +1 rounds since last check)
            v_take25_flip  -401.39 over  403 rounds, wins 60%   (+6.51 over +1 rounds since last check)
            v_x60222032  -412.23 over 2287 rounds, wins 45%   (+0.00 over +1 rounds since last check)
            v_x40223631  -453.96 over 2274 rounds, wins 45%   (+0.00 over +1 rounds since last check)
            v_take25_s10  -499.82 over 2069 rounds, wins 54%   (+0.00 over +1 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 681.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
