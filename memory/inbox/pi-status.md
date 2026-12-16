# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 6 days, 8 hours, 12 minutes; temp 40.0'C; throttled flags 0x0 (0x0 is clean); memory 37%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 9 hours; openwakeword Up 9 hours; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 9 hours

## Sync and schedule
- Pi repo copy at: b59773e 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 15 Dec 19:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 4 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      OK    60 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2752 total)
      OK    entry_stats.json updated 9 min ago
      OK    exit_rules.json updated 16 min ago
      OK    patterns.json updated 13 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +277.12 over  170 rounds, wins 41%   (-13.51 over +4 rounds since last check)
            v_x76521521  +247.81 over  174 rounds, wins 35%   (+6.98 over +4 rounds since last check)
            v_x76521532   +56.92 over  174 rounds, wins 36%   (-17.62 over +4 rounds since last check)
            v_x48507312   +12.10 over  166 rounds, wins 36%   (-17.62 over +4 rounds since last check)
            v_x84517132    +6.15 over  163 rounds, wins 35%   (-17.62 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2789 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2634 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x56501761   -31.42 over  163 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_x56501772   -31.42 over  163 rounds, wins 5%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 934.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
