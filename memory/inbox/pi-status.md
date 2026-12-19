# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 days, 10 hours, 25 minutes; temp 48.3'C; throttled flags 0x0 (0x0 is clean); memory 37%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 3 days; openwakeword Up 3 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 3 days

## Sync and schedule
- Pi repo copy at: 7997a45 4 minutes ago: Kalshi Cockpit page, practice bet buttons, queue install
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 11 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (36 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 21:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 4 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 35 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2868 total)
      OK    entry_stats.json updated 9 min ago
      OK    exit_rules.json updated 15 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +766.12 over  312 rounds, wins 22%   (+0.00 over +3 rounds since last check)
            v_x76521521  +121.43 over  312 rounds, wins 32%   (+0.00 over +3 rounds since last check)
            v_hold_s100_nypm   +51.62 over  314 rounds, wins 5%   (+0.00 over +3 rounds since last check)
            v_snipe_all    +2.70 over 2927 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_hold_s5    +0.00 over 2772 rounds, wins 0%   (+0.00 over +3 rounds since last check)
            v_x76521532   -40.18 over  312 rounds, wins 33%   (+0.00 over +3 rounds since last check)
            v_x12512272   -43.54 over  308 rounds, wins 34%   (+0.00 over +3 rounds since last check)
            v_x56501761   -94.24 over  301 rounds, wins 3%   (+0.00 over +3 rounds since last check)
            v_x56501772   -94.24 over  301 rounds, wins 3%   (+0.00 over +3 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1009.1 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
