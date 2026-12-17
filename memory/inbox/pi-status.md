# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 22 hours, 12 minutes; temp 47.2'C; throttled flags 0x0 (0x0 is clean); memory 41%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 47 hours; openwakeword Up 47 hours; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 47 hours

## Sync and schedule
- Pi repo copy at: 8f7cc80 30 minutes ago: Jarvis notes and feedback summary sync
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 8 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (23 min ago), first lines:
    MARKET AGENT PROGRESS  Thu 17 Dec 09:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 32 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2812 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 15 min ago
      OK    patterns.json updated 12 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_x76521521  +241.45 over  246 rounds, wins 33%   (+26.57 over +4 rounds since last check)
            v_x12512272  +212.53 over  242 rounds, wins 37%   (+26.39 over +4 rounds since last check)
            v_x76521532   +73.33 over  246 rounds, wins 34%   (+47.72 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2861 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2706 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s100_nyam   -37.79 over  248 rounds, wins 2%   (-55.01 over +4 rounds since last check)
            v_x56501761   -58.05 over  235 rounds, wins 4%   (+0.00 over +4 rounds since last check)
            v_x56501772   -58.05 over  235 rounds, wins 4%   (+0.00 over +4 rounds since last check)
            v_x48507312   -67.99 over  238 rounds, wins 34%   (+28.49 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 972.9 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
