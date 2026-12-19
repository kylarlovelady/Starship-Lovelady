# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 days, 16 hours, 12 minutes; temp 46.1'C; throttled flags 0x0 (0x0 is clean); memory 38%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 3 days; openwakeword Up 3 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 3 days

## Sync and schedule
- Pi repo copy at: 5dc661b3 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 19 Dec 03:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 5 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 36 of the last 96 rounds were settled by Kalshi and logged
      OK    +1 new written lessons since the last check (2875 total)
      OK    entry_stats.json updated 10 min ago
      OK    exit_rules.json updated 9 min ago
      OK    patterns.json updated 7 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100 +1125.32 over  322 rounds, wins 23%   (+0.00 over +1 rounds since last check)
            v_x76521521  +284.86 over  322 rounds, wins 33%   (+26.14 over +1 rounds since last check)
            v_x12512272  +111.60 over  318 rounds, wins 35%   (+26.14 over +1 rounds since last check)
            v_x76521532   +80.85 over  322 rounds, wins 34%   (+26.14 over +1 rounds since last check)
            v_hold_s100_nypm   +51.62 over  324 rounds, wins 5%   (+0.00 over +1 rounds since last check)
            v_snipe_all    +2.70 over 2937 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_hold_s5    +0.00 over 2782 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_x48507312   -65.96 over  314 rounds, wins 34%   (+26.14 over +1 rounds since last check)
            v_hold_s100_wkend   -67.15 over  324 rounds, wins 6%   (+105.06 over +1 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1014.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
