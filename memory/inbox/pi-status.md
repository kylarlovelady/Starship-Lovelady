# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 4 weeks, 2 days, 11 hours, 42 minutes; temp 42.2'C; throttled flags 0x0 (0x0 is clean); memory 35%; disk 14%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: alarmd Up 3 days; openwakeword Up 3 days; whisper Up 4 weeks (healthy); piper Up 4 weeks (healthy); pihole Up 4 weeks (healthy); homeassistant Up 3 days

## Sync and schedule
- Pi repo copy at: b214c3b 14 minutes ago: File Kylar's voice answers: agent rules, creators, Jarvis rules, camera plan
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 8 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (52 min ago), first lines:
    MARKET AGENT PROGRESS  Fri 18 Dec 22:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 1 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 38 of the last 96 rounds were settled by Kalshi and logged
      OK    +4 new written lessons since the last check (2872 total)
      OK    entry_stats.json updated 6 min ago
      OK    exit_rules.json updated 4 min ago
      OK    patterns.json updated 2 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_mom3_100  +911.49 over  316 rounds, wins 22%   (+145.37 over +4 rounds since last check)
            v_x76521521  +176.83 over  316 rounds, wins 32%   (+55.40 over +4 rounds since last check)
            v_hold_s100_nypm   +51.62 over  318 rounds, wins 5%   (+0.00 over +4 rounds since last check)
            v_snipe_all    +2.70 over 2931 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_hold_s5    +0.00 over 2776 rounds, wins 0%   (+0.00 over +4 rounds since last check)
            v_x12512272    -5.51 over  312 rounds, wins 35%   (+38.03 over +4 rounds since last check)
            v_x76521532   -27.18 over  316 rounds, wins 33%   (+13.00 over +4 rounds since last check)
            v_x56501761  -104.66 over  305 rounds, wins 3%   (-10.42 over +4 rounds since last check)
            v_x56501772  -104.66 over  305 rounds, wins 3%   (-10.42 over +4 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 1010.4 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
