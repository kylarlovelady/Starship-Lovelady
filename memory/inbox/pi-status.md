# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 3 days, 16 hours, 42 minutes; temp 43.3'C; throttled flags 0x0 (0x0 is clean); memory 24%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 36d3538 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Sun 13 Dec 03:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 3 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 42 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2621 total)
      OK    entry_stats.json updated 8 min ago
      OK    exit_rules.json updated 14 min ago
      OK    patterns.json updated 11 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_hold_s100_wkend   +54.29 over   18 rounds, wins 50%   (+119.85 over +4 rounds since last check)
            v_x76521532   +36.96 over   16 rounds, wins 50%   (+8.05 over +4 rounds since last check)
            v_x12512272   +33.07 over   12 rounds, wins 58%   (-13.56 over +4 rounds since last check)
            v_x48507312   +12.06 over    8 rounds, wins 62%   (+30.84 over +4 rounds since last check)
            v_x84517132    +6.11 over    5 rounds, wins 60%   (+30.84 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2631 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2476 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nyam    +0.00 over   18 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nypm    +0.00 over   18 rounds, wins 0%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 871.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
