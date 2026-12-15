# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 5 days, 7 hours, 12 minutes; temp 50.5'C; throttled flags 0x0 (0x0 is clean); memory 28%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 6f790eb 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 10 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 14 Dec 18:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 43 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2690 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 10 min ago
      OK    patterns.json updated 7 min ago
      OK    learn_report.json updated 5 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x76521521  +224.09 over   97 rounds, wins 34%   (-49.50 over +4 rounds since last check)
            v_x48507312  +217.96 over   89 rounds, wins 35%   (+38.83 over +4 rounds since last check)
            v_x84517132  +212.01 over   86 rounds, wins 34%   (+38.83 over +4 rounds since last check)
            v_x76521532  +210.58 over   97 rounds, wins 35%   (+38.83 over +4 rounds since last check)
            v_x84517131  +170.60 over   86 rounds, wins 30%   (+41.61 over +4 rounds since last check)
            v_engulf100  +130.55 over   97 rounds, wins 6%   (+86.03 over +4 rounds since last check)
            v_x20503541  +114.91 over   86 rounds, wins 29%   (+13.64 over +4 rounds since last check)
            v_x12512272   +35.82 over   93 rounds, wins 33%   (-20.34 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2712 rounds, wins 0%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 909.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
