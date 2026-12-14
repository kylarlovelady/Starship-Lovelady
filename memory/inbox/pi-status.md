# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 3 weeks, 4 days, 12 hours, 12 minutes; temp 46.6'C; throttled flags 0x0 (0x0 is clean); memory 26%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 3 weeks; whisper Up 3 weeks (healthy); piper Up 3 weeks (healthy); pihole Up 3 weeks (healthy); homeassistant Up 3 weeks

## Sync and schedule
- Pi repo copy at: 7842dbf 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: push failed (run tasks/pi_push_setup.sh)
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 11 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Sun 13 Dec 23:07
    
    1. ALIVE
      OK    service market-agent is active
      STUCK live file updated 2 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 39 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2656 total)
      OK    entry_stats.json updated 7 min ago
      OK    exit_rules.json updated 4 min ago
      OK    patterns.json updated 2 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x76521521  +171.16 over   55 rounds, wins 36%   (-0.64 over +4 rounds since last check)
            v_x12512272  +137.68 over   51 rounds, wins 37%   (-0.57 over +4 rounds since last check)
            v_x76521532   +28.98 over   55 rounds, wins 31%   (-0.70 over +4 rounds since last check)
            v_x56501761   +16.25 over   44 rounds, wins 9%   (+0.00 over +4 rounds since last check)
            v_x56501772   +16.25 over   44 rounds, wins 9%   (+0.00 over +4 rounds since last check)
            v_x12512261    +6.10 over   51 rounds, wins 8%   (+0.00 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2670 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_engulf100    +1.22 over   55 rounds, wins 2%   (-99.78 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2515 rounds, wins 0%   (+0.00 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 890.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
