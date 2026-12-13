# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 4 days, 4 hours, 42 minutes; temp 42.8'C; throttled flags 0x0 (0x0 is clean); memory 25%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: cc10404 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (52 min ago), first lines:
    MARKET AGENT PROGRESS  Sun 13 Dec 15:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 4 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 43 of the last 96 rounds were settled by Kalshi and logged
      OK    +3 new written lessons since the last check (2641 total)
      OK    entry_stats.json updated 9 min ago
      OK    exit_rules.json updated 3 min ago
      OK    patterns.json updated 0 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x12512272  +106.90 over   35 rounds, wins 43%   (+28.01 over +4 rounds since last check)
            v_engulf100  +101.00 over   39 rounds, wins 3%   (+0.00 over +4 rounds since last check)
            v_x76521521   +59.92 over   39 rounds, wins 36%   (+76.91 over +4 rounds since last check)
            v_x20503542   +48.73 over   28 rounds, wins 14%   (+45.99 over +4 rounds since last check)
            v_x56501761   +32.22 over   28 rounds, wins 14%   (+29.48 over +4 rounds since last check)
            v_x56501772   +32.22 over   28 rounds, wins 14%   (+29.48 over +4 rounds since last check)
            v_x12512261   +22.07 over   35 rounds, wins 11%   (+29.48 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2654 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2499 rounds, wins 0%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 883.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
