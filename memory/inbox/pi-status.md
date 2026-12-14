# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 5 days, 4 hours, 42 minutes; temp 45.5'C; throttled flags 0x0 (0x0 is clean); memory 25%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 2cc442f 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 10 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (52 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 14 Dec 15:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 2 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 39 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (2681 total)
      OK    entry_stats.json updated 7 min ago
      OK    exit_rules.json updated 20 min ago
      OK    patterns.json updated 18 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_engulf100  +143.93 over   85 rounds, wins 6%   (+64.46 over +4 rounds since last check)
            v_x76521521  +116.72 over   85 rounds, wins 33%   (+39.03 over +4 rounds since last check)
            v_x76521532   +72.79 over   85 rounds, wins 33%   (+34.93 over +4 rounds since last check)
            v_x48507312   +55.41 over   77 rounds, wins 32%   (+34.93 over +4 rounds since last check)
            v_x84517132   +49.46 over   74 rounds, wins 31%   (+34.93 over +4 rounds since last check)
            v_x84517131   +38.50 over   74 rounds, wins 28%   (+36.20 over +4 rounds since last check)
            v_x20503541   +22.49 over   74 rounds, wins 27%   (+34.93 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2700 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2545 rounds, wins 0%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 907.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
