# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 3 days, 42 minutes; temp 42.2'C; throttled flags 0x0 (0x0 is clean); memory 36%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 4 days; openwakeword Up 4 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 4 days

## Sync and schedule
- Pi repo copy at: 8ba56159 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 1 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 19 Dec 11:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 34 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2889 total)
      OK    entry_stats.json updated 3 min ago
      OK    exit_rules.json updated 18 min ago
      OK    patterns.json updated 16 min ago
      OK    learn_report.json updated 33 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100 +1223.79 over  337 rounds, wins 23%   (+79.42 over +2 rounds since last check)
            v_x76521521  +329.46 over  337 rounds, wins 34%   (+33.89 over +2 rounds since last check)
            v_hold_s100_wkend  +258.97 over  339 rounds, wins 8%   (+115.60 over +2 rounds since last check)
            v_x12512272  +165.59 over  333 rounds, wins 35%   (+32.90 over +2 rounds since last check)
            v_x76521532  +154.14 over  337 rounds, wins 34%   (+33.89 over +2 rounds since last check)
            v_hold_s100_nypm   +51.62 over  339 rounds, wins 4%   (+0.00 over +2 rounds since last check)
            v_x48507312   +38.01 over  329 rounds, wins 34%   (+33.89 over +2 rounds since last check)
            v_x84517132   +32.06 over  326 rounds, wins 34%   (+33.89 over +2 rounds since last check)
            v_snipe_all    +2.70 over 2952 rounds, wins 0%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1023.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
