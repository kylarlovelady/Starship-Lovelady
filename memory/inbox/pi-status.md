# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 19 hours, 12 minutes; temp 47.2'C; throttled flags 0x0 (0x0 is clean); memory 41%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 44 hours; openwakeword Up 44 hours; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 44 hours

## Sync and schedule
- Pi repo copy at: 70fb596 10 minutes ago: Daily check 2026-12-17: projects tracker update
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 2 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Thu 17 Dec 06:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 9 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 31 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2804 total)
      OK    entry_stats.json updated 14 min ago
      OK    exit_rules.json updated 23 min ago
      OK    patterns.json updated 20 min ago
      OK    learn_report.json updated 2.1 h ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +260.44 over  234 rounds, wins 37%   (+0.00 over +0 rounds since last check)
            v_x76521521  +212.25 over  238 rounds, wins 32%   (+0.00 over +0 rounds since last check)
            v_x76521532   +54.58 over  238 rounds, wins 34%   (+0.00 over +0 rounds since last check)
            v_hold_s100_nyam   +17.22 over  240 rounds, wins 1%   (+0.00 over +0 rounds since last check)
            v_snipe_all    +2.70 over 2853 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_hold_s5    +0.00 over 2698 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_x56501761   -49.34 over  227 rounds, wins 4%   (+0.00 over +0 rounds since last check)
            v_x56501772   -49.34 over  227 rounds, wins 4%   (+0.00 over +0 rounds since last check)
            v_x12512261   -59.49 over  234 rounds, wins 4%   (+0.00 over +0 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 969.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
