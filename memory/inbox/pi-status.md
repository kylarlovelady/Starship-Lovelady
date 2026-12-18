# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 days, 4 hours, 12 minutes; temp 47.2'C; throttled flags 0x0 (0x0 is clean); memory 40%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 3 days; openwakeword Up 3 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 3 days

## Sync and schedule
- Pi repo copy at: c7bcb8b 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 7 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 15:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 40 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2861 total)
      OK    entry_stats.json updated 5 min ago
      OK    exit_rules.json updated 14 min ago
      OK    patterns.json updated 10 min ago
      OK    learn_report.json updated 4 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +681.57 over  302 rounds, wins 22%   (+41.59 over +4 rounds since last check)
            v_x76521521  +158.86 over  302 rounds, wins 32%   (-31.17 over +4 rounds since last check)
            v_hold_s100_nypm   +51.62 over  304 rounds, wins 5%   (-140.92 over +4 rounds since last check)
            v_x76521532   +17.75 over  302 rounds, wins 33%   (-30.49 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2917 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2762 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x12512272    -2.18 over  298 rounds, wins 35%   (-99.28 over +4 rounds since last check)
            v_x56501761   -83.99 over  291 rounds, wins 3%   (+0.00 over +4 rounds since last check)
            v_x56501772   -83.99 over  291 rounds, wins 3%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1002.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
