# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 6 days, 12 minutes; temp 40.0'C; throttled flags 0x0 (0x0 is clean); memory 36%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 34 minutes; openwakeword Up 46 minutes; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 31 minutes

## Sync and schedule
- Pi repo copy at: f1d89a8 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: push failed (run tasks/pi_push_setup.sh)
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 15 Dec 11:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 2 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      OK    68 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2742 total)
      OK    entry_stats.json updated 7 min ago
      OK    exit_rules.json updated 13 min ago
      OK    patterns.json updated 10 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +296.03 over  158 rounds, wins 39%   (+47.37 over +4 rounds since last check)
            v_x76521521  +228.82 over  162 rounds, wins 33%   (+7.96 over +4 rounds since last check)
            v_x76521532   +62.39 over  162 rounds, wins 34%   (+0.07 over +4 rounds since last check)
            v_x48507312   +16.88 over  154 rounds, wins 34%   (-14.48 over +4 rounds since last check)
            v_x84517132   +10.93 over  151 rounds, wins 33%   (-14.48 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2777 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2622 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x56501761   -32.74 over  151 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_x56501772   -32.74 over  151 rounds, wins 5%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 926.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
