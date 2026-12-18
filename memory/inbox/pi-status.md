# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 1 day, 14 hours, 12 minutes; temp 41.7'C; throttled flags 0x0 (0x0 is clean); memory 38%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 2 days; openwakeword Up 2 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 2 days

## Sync and schedule
- Pi repo copy at: 5f1d5fe 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 4 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 01:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 36 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2839 total)
      OK    entry_stats.json updated 3 min ago
      OK    exit_rules.json updated 14 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 33 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +501.79 over  277 rounds, wins 22%   (+13.79 over +2 rounds since last check)
            v_x76521521  +272.82 over  277 rounds, wins 33%   (+0.00 over +2 rounds since last check)
            v_x12512272  +187.61 over  273 rounds, wins 36%   (+0.00 over +2 rounds since last check)
            v_x76521532  +106.76 over  277 rounds, wins 34%   (+0.00 over +2 rounds since last check)
            v_snipe_all    +2.70 over 2892 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 2737 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s100_nypm   -40.39 over  279 rounds, wins 5%   (+0.00 over +2 rounds since last check)
            v_x48507312   -53.77 over  269 rounds, wins 33%   (+0.00 over +2 rounds since last check)
            v_x84517132   -59.72 over  266 rounds, wins 33%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 988.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
