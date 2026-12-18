# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 1 day, 18 hours, 42 minutes; temp 41.1'C; throttled flags 0x0 (0x0 is clean); memory 39%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 2 days; openwakeword Up 2 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 2 days

## Sync and schedule
- Pi repo copy at: e6717e0 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 11 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (53 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 05:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 5 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 40 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2844 total)
      OK    entry_stats.json updated 10 min ago
      OK    exit_rules.json updated 1 min ago
      OK    patterns.json updated 22 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +501.79 over  282 rounds, wins 21%   (+0.00 over +4 rounds since last check)
            v_x76521521  +285.86 over  282 rounds, wins 33%   (+13.04 over +4 rounds since last check)
            v_x12512272  +143.70 over  278 rounds, wins 35%   (-43.91 over +4 rounds since last check)
            v_x76521532   +87.63 over  282 rounds, wins 34%   (+5.70 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2897 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2742 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nypm   -40.39 over  284 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_x56501761   -73.70 over  271 rounds, wins 4%   (-5.59 over +4 rounds since last check)
            v_x56501772   -73.70 over  271 rounds, wins 4%   (-5.59 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 993.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
