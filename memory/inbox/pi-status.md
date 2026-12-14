# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 4 days, 13 hours, 12 minutes; temp 46.6'C; throttled flags 0x0 (0x0 is clean); memory 30%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: d31b2b0 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Mon 14 Dec 00:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 43 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2660 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 16 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +169.48 over   55 rounds, wins 38%   (+31.80 over +4 rounds since last check)
            v_engulf100  +140.60 over   59 rounds, wins 3%   (+139.38 over +4 rounds since last check)
            v_x76521521  +126.78 over   59 rounds, wins 36%   (-44.38 over +4 rounds since last check)
            v_x76521532   +79.55 over   59 rounds, wins 34%   (+50.57 over +4 rounds since last check)
            v_x48507312   +79.42 over   51 rounds, wins 33%   (+152.34 over +4 rounds since last check)
            v_x84517132   +73.47 over   48 rounds, wins 31%   (+152.34 over +4 rounds since last check)
            v_x20503541   +20.90 over   48 rounds, wins 25%   (+61.29 over +4 rounds since last check)
            v_x56501761    +5.88 over   48 rounds, wins 8%   (-10.37 over +4 rounds since last check)
            v_x56501772    +5.88 over   48 rounds, wins 8%   (-10.37 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 891.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
