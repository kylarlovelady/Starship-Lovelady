# Pi status (auto, no secrets)
Freshness = the git commit time of this file. Ages below are counted at the moment of the snapshot.

## Pi
- up 1 week, 2 days, 19 hours, 58 minutes; temp 43.9'C; throttled flags 0x0 (0x0 is clean); memory 44%; disk 13%

## Services
- active: market-agent, phone-voice, tailscaled, docker, hub-dashboard, hub-devices, hub-kdp, hub-lights, hub-memlog, hub-oled, hub-outage, hub-satellite, hub-voice, hub-watchdog
- NOT active: none
- failed units: none
- containers: openwakeword Up 9 days; whisper Up 9 days (healthy); piper Up 9 days (healthy); pihole Up 9 days (healthy); homeassistant Up 9 days

## Sync and schedule
- Pi repo copy at: fcd1e5a 3 minutes ago: Kalshi cleanup: retire losing variants, innovator off, v_take25_flip forward test, queue 129
- last notes sync result: notes pushed to the repo
- cron jobs (script names): crew-update.sh, market-watchdog, market-supervisor, market-lab, memory_sync.sh, starship-alerts, kalshi-data-sync, task-queue, series-catalog, jarvis-mic, jarvis-watch

## Markets agent (practice money)
- agent data last written: 0 min ago; mode shown by the agent: ?; live-run flags: {"live_run_active": false, "last_run_live": false}
- supervisor report (9 min ago), first lines:
    MARKET AGENT PROGRESS  Sat 28 Nov 07:07
    
    1. ALIVE
      OK    service market-agent is active
      OK    live file updated 0 min ago
      OK    per-second recording last wrote 0 min ago
    
    2. LEARNING (rounds turned into lessons)
      STUCK 53 of the last 96 rounds were settled by Kalshi and logged
      OK    +2 new written lessons since the last check (1921 total)
      OK    entry_stats.json updated 1 min ago
      OK    exit_rules.json updated 19 min ago
      OK    patterns.json updated 18 min ago
      OK    learn_report.json updated 6 min ago
    
    3. PRACTICE SCOREBOARD (fake money, after fees)
            v_edge10_s100_dd  +530.10 over 1432 rounds, wins 14%   (-4.02 over +2 rounds since last check)
            v_edge10_s100  +172.39 over 1432 rounds, wins 14%   (+39.79 over +2 rounds since last check)
            v_snipe_all    +2.70 over 1820 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_hold_s5    +0.00 over 1665 rounds, wins 0%   (+0.00 over +2 rounds since last check)
            v_mult25     +0.00 over    0 rounds, wins -
            v_snipe    -145.95 over 1821 rounds, wins 26%   (-9.85 over +2 rounds since last check)
            v_x64216772  -371.22 over 1918 rounds, wins 55%   (+0.51 over +2 rounds since last check)
            v_hold_s10  -375.54 over 1665 rounds, wins 56%   (+0.26 over +2 rounds since last check)
            v_x60222032  -401.99 over 1883 rounds, wins 55%   (+0.51 over +2 rounds since last check)

## Jarvis (phone voice), last 24 h
- turns: 0; errors: 0; ignored blips: 0; last activity: 514.6 h ago
- hang-ups: none
- time to first words: no answers logged yet

## Pi-hole
- Pi-hole container is up and healthy, but I need its password to read stats (run tasks/pihole_key.sh once).

## Notes
- Jarvis note files: 0 (synced to memory/inbox)
