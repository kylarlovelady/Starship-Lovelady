# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 1 day, 8 hours, 42 minutes; temp 40.0'C; throttled flags 0x0 (0x0 is clean); memory 38%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 2 days; openwakeword Up 2 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 2 days

## Sync and schedule
- Pi repo copy at: 4287863 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Thu 17 Dec 19:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 30 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2828 total)
      OK    entry_stats.json updated 0 min ago
      OK    exit_rules.json updated 17 min ago
      OK    patterns.json updated 14 min ago
      OK    learn_report.json updated 64 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x76521521  +237.37 over  265 rounds, wins 33%   (-24.70 over +2 rounds since last check)
            v_x12512272  +171.39 over  261 rounds, wins 36%   (+0.00 over +2 rounds since last check)
            v_x76521532   +68.67 over  265 rounds, wins 34%   (+0.00 over +2 rounds since last check)
            v_snipe_all    +2.70 over 2880 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 2725 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s100_nypm   -40.39 over  267 rounds, wins 5%   (+0.00 over +2 rounds since last check)
            v_mom3_100   -44.76 over  265 rounds, wins 22%   (-95.01 over +2 rounds since last check)
            v_x56501761   -58.05 over  254 rounds, wins 4%   (+0.00 over +2 rounds since last check)
            v_x56501772   -58.05 over  254 rounds, wins 4%   (+0.00 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 983.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
