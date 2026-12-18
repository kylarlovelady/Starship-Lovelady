# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 1 day, 19 hours, 12 minutes; temp 46.1'C; throttled flags 0x0 (0x0 is clean); memory 41%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 2 days; openwakeword Up 2 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 2 days

## Sync and schedule
- Pi repo copy at: b0ff538 10 minutes ago: Daily check 2026-12-18: brief, projects, changelog
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 8 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 06:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 44 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2848 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 15 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +501.79 over  286 rounds, wins 21%   (+0.00 over +4 rounds since last check)
            v_x76521521  +211.45 over  286 rounds, wins 33%   (-74.41 over +4 rounds since last check)
            v_x12512272  +143.58 over  282 rounds, wins 35%   (-0.12 over +4 rounds since last check)
            v_x76521532   +62.68 over  286 rounds, wins 34%   (-24.95 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2901 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2746 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nypm   -40.39 over  288 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_x56501761   -73.70 over  275 rounds, wins 4%   (+0.00 over +4 rounds since last check)
            v_x56501772   -73.70 over  275 rounds, wins 4%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 993.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
