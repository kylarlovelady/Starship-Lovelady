# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 6 days, 22 hours, 12 minutes; temp 46.6'C; throttled flags 0x0 (0x0 is clean); memory 40%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 23 hours; openwakeword Up 23 hours; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 23 hours

## Sync and schedule
- Pi repo copy at: 8dd2a79 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 7 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Wed 16 Dec 09:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 45 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2780 total)
      OK    entry_stats.json updated 3 min ago
      OK    exit_rules.json updated 8 min ago
      OK    patterns.json updated 4 min ago
      OK    learn_report.json updated 20 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +423.50 over  204 rounds, wins 40%   (+70.10 over +4 rounds since last check)
            v_x76521521  +358.28 over  208 rounds, wins 34%   (+45.29 over +4 rounds since last check)
            v_x76521532  +191.33 over  208 rounds, wins 37%   (+37.23 over +4 rounds since last check)
            v_x48507312  +107.67 over  200 rounds, wins 36%   (+37.23 over +4 rounds since last check)
            v_x84517132  +101.72 over  197 rounds, wins 36%   (+37.23 over +4 rounds since last check)
            v_hold_s100_nyam   +17.22 over  210 rounds, wins 1%   (+64.36 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2823 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2668 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x56501761   -18.48 over  197 rounds, wins 5%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 948.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
