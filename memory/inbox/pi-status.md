# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 4 days, 14 hours, 4 minutes; temp 49.9'C; throttled flags 0x0 (0x0 is clean); memory 54%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: b71357e 2 minutes ago: Volume signals in multi-market backtest, queue 161
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 5 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (15 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 14 Dec 01:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 3 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 47 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2664 total)
      OK    entry_stats.json updated 8 min ago
      OK    exit_rules.json updated 6 min ago
      OK    patterns.json updated 5 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +150.73 over   59 rounds, wins 39%   (-18.75 over +4 rounds since last check)
            v_engulf100  +140.60 over   63 rounds, wins 3%   (+0.00 over +4 rounds since last check)
            v_x76521521  +127.63 over   63 rounds, wins 37%   (+0.85 over +4 rounds since last check)
            v_x48507312   +83.19 over   55 rounds, wins 35%   (+3.77 over +4 rounds since last check)
            v_x84517132   +77.24 over   52 rounds, wins 33%   (+3.77 over +4 rounds since last check)
            v_x76521532   +61.90 over   63 rounds, wins 35%   (-17.65 over +4 rounds since last check)
            v_x56501761    +5.88 over   52 rounds, wins 8%   (+0.00 over +4 rounds since last check)
            v_x56501772    +5.88 over   52 rounds, wins 8%   (+0.00 over +4 rounds since last check)
            v_x84517131    +5.32 over   52 rounds, wins 29%   (+2.64 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 892.8 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
