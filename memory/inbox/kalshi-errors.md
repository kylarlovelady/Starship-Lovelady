# Kalshi errors (queue 142, Sun 13 19:52)
```
tick err field, last 300 rows: {'{"bybit": "HTTPError: HTTP Error 403: Forbidden"}': 32}
x keys: ['kraken']
--- systemctl status:
● market-agent.service - BTC 15-minute market agent (paper mode)
     Loaded: loaded (/etc/systemd/system/market-agent.service; enabled; preset: enabled)
     Active: active (running) since Wed 2026-11-18 11:18:03 CST; 3 weeks 4 days ago
 Invocation: 2487d80a7e5c4047a962922ce45396a9
   Main PID: 2095 (python3)
      Tasks: 6 (limit: 9626)
        CPU: 2w 2d 8h 26min 45.243s
     CGroup: /system.slice/market-agent.service
             └─2095 /usr/bin/python3 /home/kylarlovelady/starship/markets/collector.py

Dec 12 19:32:08 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:32:08 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 19:33:07 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:33:07 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 19:48:02 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 19:48:02 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 12 20:06:07 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 12 20:06:07 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
Dec 13 19:47:57 LoveladyMainAiHub python3[2095]: collector updated, restarting
Dec 13 19:47:57 LoveladyMainAiHub python3[2095]: market agent started (paper mode)
--- tail supervisor.log
        v_take25_s250 -19710.25 over 2505 rounds, wins 47%   (+0.00 over +0 rounds since last check)
        v_hold_s500 -25110.55 over 2505 rounds, wins 37%   (+0.00 over +0 rounds since last check)
        v_take25_s500 -38873.36 over 2505 rounds, wins 47%   (+0.00 over +0 rounds since last check)
  STUCK strategies are still settling rounds
        strategies positive with 50+ rounds: v_snipe_all

4. EVIDENCE SEARCH
        signal scan has not produced a result yet (needs ~60 recorded rounds; run python3 signals.py)

VERDICT: NEEDS ATTENTION: 3 thing(s) stuck: 41 of the last 96 rounds were settled by Kalshi and logged; +0 new written lessons since the last check (2647 total); strategies are still settling rounds
Experiment board is full (12). Not inventing more until you clear space; every experiment keeps trading.
Scoreboard (per dollar staked, last 72 h): best v_engulf100 +104.7% (1), v_x12512272 +27.8% (24), v_x56501761 +26.8% (7); worst v_x84517131 -36.1% (20), v_mom3_100 -105.2% (1). 12 experiments live.
--- tail alerts.log
2026-12-10 22:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 35 of the last 96 rounds were settled by Kalshi and log
2026-12-11 04:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 39 of the last 96 rounds were settled by Kalshi and log
2026-12-11 10:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 39 of the last 96 rounds were settled by Kalshi and log
2026-12-11 16:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: live file updated 7 min ago; 41 of the last 96 rounds w
2026-12-11 22:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 42 of the last 96 rounds were settled by Kalshi and log
2026-12-12 04:07:02 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: live file updated 8 min ago; 45 of the last 96 rounds w
2026-12-12 11:07:02 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: live file updated 4 min ago; 45 of the last 96 rounds w
2026-12-12 17:07:02 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: live file updated 6 min ago; 47 of the last 96 rounds w
2026-12-13 00:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: live file updated 8 min ago; 43 of the last 96 rounds w
2026-12-13 06:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 44 of the last 96 rounds were settled by Kalshi and log
2026-12-13 12:07:02 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 39 of the last 96 rounds were settled by Kalshi and log
2026-12-13 18:07:01 MUTED (Kylar wants only Pi-problem alerts; touch ~/market-data/market_alerts.on to turn Kalshi alerts back on): Agent progress check | Market agent needs attention: 41 of the last 96 rounds were settled by Kalshi and log
--- tail lab.log
  adds to winners          
  stake                    
  with(+1)/against(-1)     
  earliest minute (sec)    
  min profit $             
  price band (mid / cheap 2-15c / lottery .5-5c) 
  best signals to trigger on: 

0 of the top 0 rules held up on the newest rounds. With 0 rules tried, some look good by luck alone: trust only a rule that keeps winning as more rounds arrive (check again tomorrow).

PROMOTED (won on unseen rounds in 3+ separate runs over 12+ hours): none yet. That is expected this early.
Response learner: holding scores older -5.4 / newer -5.8 cents per contract. cut at -25%: older -4.2 newer -5.4; cut at -35%: older -3.5 newer -4.1; cut at -50%: older -4.2 newer -3.5; cut at -70%: older -3.8 newer -5.1. Best that beat hold
--- any traceback in the newest ticks/state files? grep Traceback in logs:
ls: cannot access '/home/kylarlovelady/market-data/sim*.json': No such file or directory
-rw-r--r-- 1 kylarlovelady kylarlovelady     71 Nov 15 11:43 /home/kylarlovelady/market-data/run.json
-rw-r--r-- 1 kylarlovelady kylarlovelady 437750 Dec 13 19:52 /home/kylarlovelady/market-data/state.json
```
