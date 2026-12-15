# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 5 days, 21 hours, 34 minutes; temp 46.6'C; throttled flags 0x0 (0x0 is clean); memory 55%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: ee6b1a8 3 minutes ago: Queue 162: read-only Home Assistant inventory for alarms, Blink, thermostat
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 5 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (45 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 15 Dec 08:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 6 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 58 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2731 total)
      OK    entry_stats.json updated 11 min ago
      OK    exit_rules.json updated 22 min ago
      OK    patterns.json updated 20 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x76521521  +157.90 over  151 rounds, wins 32%   (+30.71 over +4 rounds since last check)
            v_x76521532   +81.80 over  151 rounds, wins 35%   (-44.12 over +4 rounds since last check)
            v_x48507312   +50.84 over  143 rounds, wins 35%   (-44.12 over +4 rounds since last check)
            v_x12512272   +48.15 over  147 rounds, wins 36%   (-44.11 over +4 rounds since last check)
            v_x84517132   +44.89 over  140 rounds, wins 34%   (-44.12 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2766 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2611 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nyam    +0.00 over  153 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x56501761   -22.34 over  140 rounds, wins 5%   (-19.11 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 924.2 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
