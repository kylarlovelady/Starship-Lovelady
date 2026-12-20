# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 3 days, 7 hours, 7 minutes; temp 50.5'C; throttled flags 0x0 (0x0 is clean); memory 36%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 4 days; openwakeword Up 4 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 4 days

## Sync and schedule
- Pi repo copy at: 4f8de4fb 3 minutes ago: Echo run 5: clip length likely STT wait, queue 217 read-only check
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 11 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (18 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 19 Dec 18:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 8 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 30 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2895 total)
      OK    entry_stats.json updated 13 min ago
      OK    exit_rules.json updated 11 min ago
      OK    patterns.json updated 9 min ago
      OK    learn_report.json updated 2.1 h ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100 +1043.37 over  345 rounds, wins 23%   (+0.00 over +0 rounds since last check)
            v_x76521521  +229.67 over  345 rounds, wins 33%   (+0.00 over +0 rounds since last check)
            v_x12512272  +119.72 over  341 rounds, wins 35%   (+0.00 over +0 rounds since last check)
            v_x76521532   +73.63 over  345 rounds, wins 34%   (+0.00 over +0 rounds since last check)
            v_hold_s100_nypm   +51.62 over  347 rounds, wins 4%   (+0.00 over +0 rounds since last check)
            v_snipe_all    +2.70 over 2960 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_hold_s5    +0.00 over 2805 rounds, wins 0%   (+0.00 over +0 rounds since last check)
            v_hold_s100_wkend   -51.77 over  347 rounds, wins 8%   (+0.00 over +0 rounds since last check)
            v_x48507312   -61.71 over  337 rounds, wins 34%   (+0.00 over +0 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1029.8 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
