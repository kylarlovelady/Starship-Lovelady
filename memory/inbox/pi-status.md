# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 days, 5 hours, 4 minutes; temp 43.3'C; throttled flags 0x0 (0x0 is clean); memory 37%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 3 days; openwakeword Up 3 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 3 days

## Sync and schedule
- Pi repo copy at: 5603637 3 minutes ago: File 12-18 voice-call list into todo.md; queue 197 mic gain look
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 9 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (15 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 16:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 11 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 40 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2861 total)
      OK    entry_stats.json updated 16 min ago
      OK    exit_rules.json updated 1 min ago
      OK    patterns.json updated 23 min ago
      OK    learn_report.json updated 64 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +703.25 over  303 rounds, wins 22%   (+21.68 over +1 rounds since last check)
            v_x76521521  +134.03 over  303 rounds, wins 32%   (-24.83 over +1 rounds since last check)
            v_hold_s100_nypm   +51.62 over  305 rounds, wins 5%   (+0.00 over +1 rounds since last check)
            v_snipe_all    +2.70 over 2918 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_hold_s5    +0.00 over 2763 rounds, wins 0%   (+0.00 over +1 rounds since last check)
            v_x76521532    -7.08 over  303 rounds, wins 33%   (-24.83 over +1 rounds since last check)
            v_x12512272   -27.01 over  299 rounds, wins 34%   (-24.83 over +1 rounds since last check)
            v_x56501761   -83.99 over  292 rounds, wins 3%   (+0.00 over +1 rounds since last check)
            v_x56501772   -83.99 over  292 rounds, wins 3%   (+0.00 over +1 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1003.7 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
