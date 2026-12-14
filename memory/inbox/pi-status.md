# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 4 days, 19 hours, 12 minutes; temp 48.3'C; throttled flags 0x0 (0x0 is clean); memory 29%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 157f54f 12 minutes ago: Daily check 2026-12-14: brief, projects, changelog
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 4 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (22 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 14 Dec 06:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 46 of the last 96 rounds were settled by Kalshi and logged
      STUCK +0 new written lessons since the last check (2673 total)
      OK    entry_stats.json updated 0 min ago
      OK    exit_rules.json updated 1 min ago
      OK    patterns.json updated 22 min ago
      OK    learn_report.json updated 116 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_engulf100  +140.60 over   72 rounds, wins 3%   (+0.00 over +0 rounds since last check)
            v_x76521521  +127.25 over   72 rounds, wins 35%   (+0.00 over +0 rounds since last check)
            v_x48507312   +88.86 over   64 rounds, wins 33%   (+0.00 over +0 rounds since last check)
            v_x84517132   +82.91 over   61 rounds, wins 31%   (+0.00 over +0 rounds since last check)
            v_x76521532   +67.57 over   72 rounds, wins 33%   (+0.00 over +0 rounds since last check)
            v_x12512272   +52.02 over   68 rounds, wins 35%   (+0.00 over +0 rounds since last check)
            v_x20503541   +22.87 over   61 rounds, wins 25%   (+0.00 over +0 rounds since last check)
            v_x84517131   +10.11 over   61 rounds, wins 28%   (+0.00 over +0 rounds since last check)
            v_snipe_all    +2.70 over 2687 rounds, wins 0%   (+0.00 over +0 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 897.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
