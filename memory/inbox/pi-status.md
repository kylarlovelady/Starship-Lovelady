# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 5 days, 23 hours, 38 minutes; temp 43.3'C; throttled flags 0x0 (0x0 is clean); memory 37%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 46 seconds; openwakeword Up 13 minutes; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 30 seconds

## Sync and schedule
- Pi repo copy at: 798e1ca 5 minutes ago: alarmd: bulletproof timers and alarms in their own container, Jarvis agent calls it first (queue 177)
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 8 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (49 min ago), first lines:
    MARKET AGENT PROGRESS  Tue 15 Dec 10:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 4 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      OK    65 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2738 total)
      OK    entry_stats.json updated 9 min ago
      OK    exit_rules.json updated 0 min ago
      OK    patterns.json updated 21 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +248.66 over  154 rounds, wins 38%   (+85.51 over +4 rounds since last check)
            v_x76521521  +220.86 over  158 rounds, wins 33%   (-0.74 over +4 rounds since last check)
            v_x76521532   +62.32 over  158 rounds, wins 34%   (+5.41 over +4 rounds since last check)
            v_x48507312   +31.36 over  150 rounds, wins 34%   (+5.41 over +4 rounds since last check)
            v_x84517132   +25.41 over  147 rounds, wins 33%   (+5.41 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2773 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2618 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x56501761   -32.74 over  147 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_x56501772   -32.74 over  147 rounds, wins 5%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 926.3 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
