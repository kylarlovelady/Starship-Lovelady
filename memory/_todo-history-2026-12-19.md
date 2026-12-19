# To-do history (the full old list, moved here 2026-12-19 when todo.md was reorganized by owner; nothing deleted)

## Added 2026-11-10 (Kylar: adjust Kalshi without me telling you)
- Daily check: report round counts for v_hold_s250_cheap100, _agree, _dd, _cheap100_dd, v_edge10_s100, v_edge10_s100_dd; Wed Nov 11 pick winners and retire losers (rule in kalshi-ai.md Status). Live stays OFF until Kylar says yes.

## Added 2026-11-09 20:42 (Kalshi)
- Review the two forward tests (v_hold_s250_cheap100 and v_hold_s250_agree) against v_hold_s250 on the same rounds around Wed Nov 11 morning, once they have about 100 rounds. The daily 6:17 am check should mention how many rounds they have. Also owed: new Kalshi API key (expired/expiring Nov 9; steps one at a time, key never in the repo) and the Kylar decision on live stake sized from the account.

## Added 2026-11-09 10:31 (Kylar)
- KDP: UPLOAD THE NEW COVERS AND INTERIORS to Amazon KDP for the 4 live Process Operator books (navy, forest green, burgundy, orchid purple): LOVELADY LLC is off the back cover and tiny on the very last page (blank page, no lines, no page number, centred at the bottom). Waiting on the Pi to finish the rebuild (queue 104; Pi offline since 09:00, home Wi-Fi out). Files will be in memory/inbox/kdp-preview/<slug>/ (cover.pdf, interior.pdf, last-page.png). Per book at KDP: Edit content, replace manuscript (interior.pdf) and cover (cover.pdf), Launch Previewer, Approve, Publish; it goes back through review. Navy title lowercase o already fixed by Kylar 2026-11-09. KDP hardcovers cannot print inside the cover (endpapers blank), so the LLC mark is on the last interior page, facing the inside of the back cover. Lab Operator not listed yet, so it just gets the new files when listed.

Open items on top. When finished, move the line to Done with the date (never delete). Dropped items go to _archive.md.

## LIVING ROOM BUILD (Kylar by voice, 2026-11-07)
- New compact powerhouse PC for the TV-stand cubby, wall touchscreen Pi panel (keys-holder spot), digital calendar, PoE wiring. Full notes and research: projects/living-room-build.md. Waiting on: cubby measurements, budget, TikTok models. Also: look at the desktop spec check and cleanup first (old white tower).

## HOME JARVIS FALSE WAKE-UPS: agents keep working on it (Kylar, 2026-11-07 12:24)
- Kylar and Sharee talk and Jarvis wakes up; he wants a mic mute on the Starship (built 11-07: chip under the clock + Workshop Control board, tab Jarvis mic) and agents watching wake-ups and tuning on their own.
- Watcher: tasks/jarvis_watch.py every 5 min -> memory/inbox/jarvis-wake-report.md. Claude reviews it at scheduled check-ins (4 PM, 8 PM, 11 PM, 8 AM) and, if 3+ false wake-ups in 24 h, raises the threshold by 0.05 with tasks/jarvis_tune.sh (max 0.92), noting it in changelog; lowers it if real commands get missed.
- Bigger fixes still open: echo cancellation / better mic (Sonic XVF3800 idea), custom wake word "Penelope", the wake word model currently preloaded is alexa while the satellite asks for hey_jarvis (check which one really runs), voice ID.

## STARSHIP NEXT (Kylar by voice, 2026-11-06 night; build in text chat)
- Kalshi board: old full betting page first (DONE 11-07, tab order); later go through that page and cut what he does not need.
- Security Office board: Pi health (memory/temp/disk), Pi-hole status, green/red online lights, WATCHDOG PROOF (when each check last ran, warn if stale).
- Captain's Office: project status (what waits on whom) plus checks list with last-passed times.
- Safe: token usage estimate (Claude, voice assistant/OpenAI) plus tap-through to the provider billing pages; exact balance maybe later via an admin key Kylar creates on the Pi.
- One room per project (Kalshi office with its own agent, freeze drying office, more later); Claude is Captain reporting over them; real agents need a per-agent budget and ask-before-spend (under $100/month overall).
- Tomorrow-ish: Kylar sends links/screenshots/project list; offline AI model idea (storage/RAM question, wait before buying); desktop PC (Best Buy gaming, white, RGB): run spec check, then clean and optimize before using it for big jobs (Pi stays the always-on brain). Finish and test current things before starting new projects.

## STARSHIP: GO OVER EVERY ROOM AND FIX BUGS (Kylar, 2026-11-06 23:22)
- Walk through each room one by one (Conference, Captain's Office, Security Office, Training Room, Workshop, Data Archive, Sleeping Quarters, corridors) zoomed in on phone and desktop. For each: every clickable works, text fits, nothing overlaps or ghosts, zoom/drag feels right, the board tabs show real data.
- Known to check: zoom-in glitches Kylar saw (11-06), Hub tabs (iframes) blank or PIN problems, fly-to leaves the room low on tall phone screens, sample numbers still on Voice training tab, candle overlapping the Screen saver board.
- Then: Hub merge leftovers (control board restart buttons), Pi screen saver.

## Open
- 2026-11-06 FRIENDLY ACTIVITY VIEW (Kylar) FIRST VERSION BUILT 2026-11-06 (activity.html on :8095; still to do: delete per device, per-app alerts, grouping tweaks, name the Unknown list):  a page on the Hub (Pi-hole data) showing each device's activity in 12-hour time (not 24-hour) and with plain-English site/app names instead of raw domains, e.g. googlevideo.com = YouTube video, rbxcdn.com = Roblox, doubleclick.net = ads. Plan: a built-in map of common domains to app names (YouTube, Netflix, Roblox, TikTok, Apple, Google, ads/trackers) plus the AI summarising unknown domains once and caching the answer; group by app so 500 lookups read as 'YouTube, 20 min'; filter by device name (kylar-iphone, sharee-iphone, warren-ipad, living-room-tv); delete button per device; alerts per app (see PI-HOLE WATCHING AND ALERTS). Pi-hole's own page cannot show 12-hour time, so this is our own view.
- 2026-11-06 NOTIFICATIONS TO KYLAR ONLY (Kylar): Sharee's phone must get none (she keeps admin in Home Assistant). DONE 2026-11-06 in code (alerts.py to HA_LIVE_DEVICE only, Kalshi alerts muted, alerts_check Pi-problems only). Still to do: confirm with Kylar that Sharee gets nothing from us and he gets Pi-problem alerts (run markets/ha_phones.py if HA_LIVE_DEVICE is not set), then find any Home Assistant automations/scripts/Jarvis tools that notify all phones or Sharee's and point them at Kylar only; remove Sharee from notification groups/targets; test one alert.
- 2026-11-06 HUB LAYOUT EDITOR BUG (Kylar screen recording 2026-11-06): on the Lovelady Hub Layout tab (iPhone), dragging the Clock/Date/Weather boxes over the preview misbehaves: boxes jump and resize, the clock text balloons far larger than its box, boxes end up in odd places. Fix the drag math (use the preview's real size and the pointer position, not page coordinates) and keep the text scaled to the box. Related to the Pi screen saver/home screen (~/hub-dashboard).
- 2026-11-06 PI-HOLE WATCHING AND ALERTS (Kylar): (1) show per-device history from Pi-hole's query log (Pi-hole already logs every lookup with the client address; default keeps about 91 days; Settings > System, query log retention); (2) let Kylar delete log entries (UI only flushes everything; per-device delete needs a small script on the Pi that removes one client's rows from the Pi-hole database); (3) alerts when a chosen device looks up a chosen site or app (YouTube, Roblox, etc.): a small watcher on the Pi that reads the Pi-hole API every minute and sends a message through the alert channel, with a cooldown so one visit is one alert; (4) optional: Pi-hole groups for Warren's iPad to block or schedule sites (Roblox, YouTube) instead of only alerting. Needs: name each device in Pi-hole (iPad address still to find), and tell Sharee and Warren it is on (family agreement). DNS shows which sites and apps connect, not content, and Private Relay/VPN/DNS-over-HTTPS can bypass it.
- 2026-11-06 STARSHIP PAGE, MOUSE NAVIGATION (Kylar): on a desktop or laptop, zooming in and then grabbing and dragging with the mouse to move the Starship does weird things. Fix so it moves smoothly: click-and-drag to pan, mouse wheel to zoom toward the cursor, no text selection or ghost-dragging of images while dragging, no page scroll fighting it, and keep the touch (iPhone) pan and pinch working. Page is index.html (+ support.js; the view is #zoom-root / #zoom-station, which today only handles touch with touch-action pan-x pan-y). Test in a desktop browser and on the phone. Ask Kylar what exactly goes wrong if it is not obvious (jumps, drifts, selects text, scrolls the whole page).
- 2026-11-06 HARDEN THE PI (Kylar, urgent before the whole house uses Pi-hole): the Pi must be very reliable and self-healing. Plan: (1) stable power supply, no brown-outs; (2) run from the NVMe drive, not an SD card (confirm what it boots from); (3) put the Pi on wired Ethernet, it is on Wi-Fi (wlan0) today; (4) watchdog that restarts Pi-hole automatically if it stops answering DNS (and alert); (5) a backup DNS for the house on the router; (6) reserve the Pi's address in the router and drop the double address (it has both 192.168.1.106 and 192.168.1.107 on wlan0); (7) test a reboot and a Pi-hole kill to prove it heals. Do before moving the router or the TVs.
- 2026-11-06 Kalshi: maker study v3 (post AT the bid, queue from book size, real tape fills) once 150+ rounds have a tape; then hour-of-day/phase filter test, fair-value model with the 60 s average; ask Kylar before recording other coins (kalshi-ai.md ideas list).
- 2026-11-06 PI SCREEN SAVER: fix the screen saver on the Pi's home screen (kiosk Chromium at http://localhost:8080, ~/hub-dashboard). Kylar did not say what it does wrong yet (blanks, never blanks, or wrong look): ask him, then check the display's screen-blanking/DPMS settings and the kiosk launch flags on the Pi.
- 2026-11-06 Kalshi $1K-Snipe: let the z-rule collect rounds; investigate every loss; first MISSED round at 00:00:06 (no book reply with 1.3 s left, status None, likely the v9.1 restart) to check; decide z threshold later (kalshi-ai.md).
- 2026-11-06 KDP: navy A and green B IN REVIEW; Kylar reports the result; then burgundy C, orchid E, Lab Operator (amazon-kdp.md, kdp_series.json).
- 2026-11-06 Cell Wi-Fi unit for Kylar (Verizon, truck/house/work, own data SIM, antenna ports): waiting on his SIM choice (separate prepaid vs connected-device line) and the hotspot tests (force LTE, check hotspot data use); then unit #2 for the buddy in Mexico (projects/cell-booster.md).
- 2026-11-06 Starship projects board is live on the Mission board; next from the build order: Captain on the Starship, Kalshi team, crew daily jobs (architecture.md).
- HOME JARVIS (Kylar 2026-11-05 15:00, urgent): at home he is very slow or does not reply at all; Kylar wants the home mic audio and what the mic heard WITH TIME STAMPS so Claude can find why replies take so long, why he sometimes does not hear him, and why there is no back-and-forth. Claude is checking HA's pipeline timeline (queue 031/032); then set up recording of home utterances (Wyoming satellite debug recording or HA assist_pipeline debug_recording_dir; needs one sudo or HA config edit) and a replay report like /report for the phone. Also stop the satellite from being restarted repeatedly (14:58 and 15:01).
- HOME SCREEN reply pop-up: Kylar does not want the custom font (settings.json font is Great Vibes) applied to the pop window that shows Jarvis replies; fix in ~/hub-dashboard/theme.html / index.html (reply and 'you' text should use the normal font).
- STARSHIP SHOULD DO THIS (Kylar 2026-11-05): the Captain and crew should do the project work and discussions, not Claude by hand. Build the real Captain: see architecture.md "Captain runtime".
- Kalshi stake ladder: measure win rate per confidence bucket on unseen rounds, then raise stakes only where it is proven (kalshi-ai.md, Kylar's idea 2026-11-05).
- Jarvis replaces Alexa: alarms, timers, thermostat, Spotify, any question. Order: fix hear/hang-up/talk-over/false wake first, then reminders and timers, thermostat, Spotify (pi-home-assistant.md).
- Poly pellets: research products and equipment (business.md).
- Dynamic Island wallet: research what is possible (needs an iPhone app) alongside iPhone Shortcuts.
- SAFETY (Kylar): F-250 pitman arm loose on the spline: torque to spec before driving; inspect front left noise. See truck-project.md.
- Jarvis reminders: one-time and repeating, spoken back at the time (build in voice server, store in voice-data, alerts via phone notify).
- KDP: pen name, one repeatable process from idea to upload, journals for plant jobs (amazon-kdp.md).
- Lovelady LLC: Claude proposes a structure for all business ideas (business.md).
- Kalshi: look up the take-profit option Kalshi offers after each trade and add it; new API key around Nov 9 (kalshi-ai.md).
- Satellite Pis for 3 bedrooms (family.md / pi-home-assistant.md).
- iPhone Shortcuts (added 2026-11-05 by Kylar): set up Siri Shortcuts for Jarvis and the Hub (e.g. "Hey Siri, Jarvis" opens/asks Jarvis, truck-mode shortcut, Hub and Starship on the home screen). Claude to list what to build, then give step-by-step taps.
- One site: after the next pull run `bash ~/starship/tasks/pi_update.sh` once (restarts Jarvis, needs the Pi password) so Jarvis /home redirects to the Hub; open http://loveladymainaihub:8081/hub and look at the new Overview tab. Tell Claude what else to fold in.
- Home screen: confirm the frosted bubble looks right and the cursor line is gone (revert: copy index.html.bak-glass back in ~/hub-dashboard). Tell Claude if you want it bigger/smaller/clearer.
- Pi-hole: confirm it is answering, pilot on the iPad, then phones, then TVs; turn off Private Wi-Fi Address/Private Relay/VPN/Private DNS on devices; name the 11 unnamed devices; then feed its stats into Starship/Jarvis (see architecture.md).
- On the Pi: `cd ~/starship && git pull -q; bash ~/starship/tasks/pi_update.sh ha` (installs alerts, Kalshi sync, task queue, restarts Jarvis, installs the home-speaker add-on), then add the Jarvis Hub integration in Home Assistant (steps print at the end).
- 2026-11-09: redo Kalshi API location verification (kalshi.com Profile, API keys); do weekly.
- 2026-11-24 noon: ElevenLabs decision (renews Nov 26).
- Pi: confirm net watchdog installed; confirm home screen cursor line is gone.
- Jarvis: after update, test in the parked truck (page, Truck mode, barge-in), tag misses in /lab, enroll family voices, run pi_push_setup.sh; test Back Tap and the 6 s hands-free shortcut; try the web page wake word; later voice ID.
- Home screen: readability on busy backgrounds.
- At home: unmute mic and test Hey Jarvis; switch Assist STT to OpenAI Whisper; router reservations; Pi-hole pilot (see pi-home-assistant.md).
- Empty the janitor trash (57 items, check the Hub first); encrypted off-Pi backups (destination undecided); check OpenAI key "Last used" dates.
- Tell Claude about the truck/vehicle projects so truck-project.md can be filled in.
- Starship: replace sample rows on the crew board/decision log with real data; make the HA speaker pipeline use shared memory (or route it through phone-voice); optional daily Claude check that files inbox notes and writes a morning brief.
- Run `bash ~/starship/tasks/memory_sync.sh` once after the update so pi-status.md appears in the repo.

## Done
- 2026-11-05: Network watchdog installed on the Pi (root cron every 2 min, log /var/log/net_watchdog.log, persistent journal). Confirmed by Kylar.
- 2026-11-05: Jarvis voice server live on the Pi with Brian voice, Siri Shortcut working.
- 2026-11-05: Shared memory split into topic files; Hub Notes migrated.
- 2026-11-05: Pi can push notes to the repo (deploy key) and syncs every 30 min.
- 2026-11-01: KDP identity verification.
- 2026-11-01: Bitwarden 2-step login and recovery code.
- 2026-11-06 Starship page loading FIXED (stray semicolon in the 15 s refresh broke the whole script); Hub tab clean-up still open (was: Pi home pages are sloppy and cluttered, and the Starship page is not loading (reported b...)
- 2026-11-06 per-second ticks found: ~/market-data/ticks-*.jsonl, 268 rounds used by the close study (was: Maker study found 0 rounds of tick data; Claude to check where the per-second ticks are ...)
- 2026-11-06 reviewed in the sniper/close studies (was: Kalshi: review 12 h results in the morning....)

- [ ] 2026-11-06 Galaxy Note 20 Ultra repurpose: Kylar asked for ideas (terminal / screen / sensors / Linux). Ask: truck or home, has SIM, which carrier model. Termux + Tailscale needs no unlock; full Linux needs an unlocked bootloader (US Snapdragon models are locked).

## Starship video review 2026-11-08 (still open)
- Clock and Jarvis mic chip cover wall boards when zoomed in.
- Tap highlight is a plain rectangle that clips (library, captain).
- (done 11-08) Candle on the Screen saver board removed.
- Crew achievements and other boards still show sample data.
- Screen saver editor: preview text tiny on phone.
- Crew sprites at the door cut off at the bottom when zoomed.

## Added 2026-11-09 04:30 (Kylar by voice in the truck)
- STARSHIP REWORK (center of everything): start from 3 questions on open (what needs me now / how are the money things / what is printing), plus a plain menu that jumps to any room. Add three offices: KDP (sales, live books, what to print or write next), Kalshi (wallets, today profit, health), Bambu Labs (current print, time left, next plate). Fix zoom bugs (rooms too small, boards overlapping, jumbled info). Build layout first, wire one data feed at a time (KDP sales and printer need real data sources).
- CREW THAT WORKS ALONE: each agent gets a standing job on a schedule, writes what it did for the morning, checks and fixes its own work, hard limits (no real money moves, nothing deleted, spend under $100 a month; anything past limits goes to Kylar for yes/no). Kylar has GitHub and TikTok finds about agent workers to send in text; Claude reviews each: what it does, fit for Starship, effort.
- KDP: all four colours of Process Operator are live on Amazon (Kylar, 2026-11-09). Update amazon-kdp.md once he confirms the Lab Operator state.
- Market check for selling the case (see business.md).
- Voice calls cannot read or write files; anything said by voice is saved here when Kylar opens the text chat. A 7 AM phone reminder holds the same list as backup.

## 2026-12-18 list from Kylar's voice call (file these, none done yet)
- [ ] Jarvis wake word: after the stricter setting (0.9, trigger-level 3) it only hears Kylar when he YELLS "Hey Jarvis"; TV false triggers are down (0 in 24 h) but it is deaf to a normal voice. Mic signal is weak (clip peaks 1,200-4,800 of 32,767, floor ~250-320). Fix order: raise mic gain, find the score gap between his normal voice and the TV, set threshold between them, and if still bad buy a better mic (ReSpeaker / Anker PowerConf class). Also: a 920 s "listening" clip on Wed 10:37 = stuck listening needs a hard cap.
- [ ] Jarvis replies are slow: local Whisper took 6.8 s for 8.8 s of speech; move speech-to-text to the cloud. Timer test ("set a timer for one minute") never confirmed by Kylar.
- [ ] Kalshi: RECORD THE LIVE ORDER BOOK every 1-2 s (with depth) so scalps can be tested; stored quote k is up to 45 s stale. Then test quick in-and-out scalps with order-book exits (cut the trade when the book stops pushing), fees in. Kylar: ~95% of 15-minute Bitcoin callers scalp, almost never hold to the end (except on big news); his theory: many bots trade the same signals so reactions are predictable.
- [ ] Kalshi research: look at Twitter/X, YouTube and teachers on 15-minute Bitcoin; rank which signals they say matter (volume, liquidations, order book, OI, RSI, candles...) and test every one on our data. "REI" is probably RSI (already tested: no edge alone).
- [ ] iPhone widgets: (1) TradingView-style Bitcoin chart widget, (2) Kalshi 15-minute Bitcoin widget (price, countdown, order book, volume) stacked on the home screen; widgets are display-only so Buy / Cash Out live on the page that opens when tapped. Kylar accepts the risk of buttons on a phone with a lock; practice mode first, he confirms before live. Needs a new Kalshi API key (old one expired Nov 9; say "start Kalshi key").
- [ ] Parked: tailing Discord callers (reading their chat and stream). Not doing it (Discord rules on personal-account automation, survivorship bias, delay). Revisit only if a bot-friendly route appears.

## 2026-12-18 (second voice call, Kylar driving)
- [ ] TikTok / GitHub ideas: Kylar has ~20 bookmarked videos of projects. Best way to send: paste the links (GitHub repo link beats the TikTok link; add one line on what caught his eye), a batch of ~5 first. Claude sorts into fits the Starship / worth testing / skip. Also the Anthropic video on building real multi-agent teams: send the link.
- [ ] Agent audit (answered 12-18): Kylar believes the Kalshi, Librarian, maintenance and Captain agents are separate real agents. TRUE running agents: Kalshi practice agent (market-agent service + supervisor + innovator), the daily 6:17 am scheduled Claude check, the 3-minute task queue, 5-minute alert checker, 30-minute notes sync, home voice health check (new 12-15). NOT running as agents: Librarian, Mechanic/maintenance, Trainer, Security crew, and the Captain (the Captain is Claude chats; see architecture.md "Captain runtime", Nov 5). Next: make Mechanic (voice/Pi health + safe auto-fix) and Librarian (daily file-notes) real scheduled jobs.
- [ ] iPhone widgets list: (1) shift clock + calendar in one widget (needs his rotation: days on/off, when days/nights switch; calendar next events), (2) Kalshi 15-min Bitcoin, (3) TradingView-style Bitcoin chart; later ideas: Clute/West Columbia weather line, countdown to days off, house widget (thermostat, camera, door lock), Jarvis status light, family photo, baby tracker. Kylar: wait until he has spare time to look at all widgets together.

## 2026-12-18 NEXT JARVIS PROJECT (Kylar, voice, ahead of Mechanic and Librarian): the "Jarvis Coach" agent that keeps making Jarvis better
- Kylar's idea: the mic should be recorded all day in a short rolling window; whenever Jarvis wakes, or someone tried to wake it, the agent pulls that audio and decides: real wake-up, false trigger (TV), or MISSED (he said "Hey Jarvis" 4 times before it caught him). Then it adjusts settings and reports what it changed, striving to make Jarvis perfect.
- Kylar's rules: do NOT keep the house audio. Keep only a short rolling buffer (a couple of hours, at most a day); once a stretch is judged "nothing happened, nobody tried to talk to Jarvis" it is deleted at once. Audio stays on the Pi, never in the repo. Keep only tiny stats/notes (time, wake score, verdict, what changed).
- Design: (1) rolling buffer of the last ~2 h in small chunks (tee off hub-mic.py or a second reader), auto-delete; (2) every few minutes score each chunk with the wake word model, flag near-misses (score between about 0.3 and the threshold) and the transcript of what was said (local Whisper); (3) wake-ups get a verdict; clips around wake-ups and near-misses are kept for review for a few days, everything else is deleted after judging; (4) Coach may only change safe settings on its own (wake threshold 0.6-0.92, trigger-level 1-3, mic boost 1-4x), one change at a time, each logged in tune-log with a one-line undo, and a report in memory/inbox; anything bigger (new mic, model change) is a to-do for Kylar; (5) reports every day to the morning brief: misses, false triggers, settings changed.
- Needs first: mic boost test (queue 198 done 12-18 16:25), the weak-mic question, and cloud transcription for speed. Build when Kylar is home to test.

## 2026-12-18 (voice call, Kylar driving)
- [ ] Find-my-phone shortcut: iPhone Shortcuts automation that runs when a text from Sharee's number contains a secret phrase (not a phrase anyone would send by accident): turn off silent mode, turn off Do Not Disturb/Focus, set volume to full. Then she calls it. Turn off "Ask Before Running" for the message trigger. Won't work if the phone is off or dead. Walk Kylar through it one step at a time when he is parked at home.
- [ ] Living-room universal remote (one big widget on the last Home Screen page): TV power, volume, input; PS5 and the PC (both on the living room TV); the Love Sack (remote, subwoofer, speakers): turn it on with the volume and adjust its settings. Idea for how: Home Assistant is on the Pi 5; needs the parts that can be controlled: TV model (network/CEC/IR), PS5 (HDMI-CEC or HA PS5 integration), PC (Wake-on-LAN), and the Love Sack/sub/speakers (what remote type: IR, RF or Bluetooth? model names). Likely add a cheap IR/RF blaster (e.g. Broadlink) for what has no network control. A widget is display plus buttons that open Shortcuts or HA; Kylar to give the TV, PS5, speaker and Love Sack model names or photos.

## 2026-12-18 19:45 Google Calendar widget (Kylar asked; he and Sharee both add events)
- [x] DONE 2026-12-18 (artifact "Family Agenda", Kylar picked design B, 4 day columns; small/medium are an agenda list): iPhone widget: today + next 3 days from the shared Google Calendar, clean look, SAME colors as in Google Calendar (colors have meaning to him). BLOCKED: the Google Calendar connector is not connected to his Claude account (not installed). Unblock: Kylar connects Google Calendar in Claude's connector settings (Settings > Connectors), then asks again in a new chat (his yes to read the calendar once applies only in the chat where he said it). Notes: the connector has list_calendars (calendar colors) and list_events; the widget loads by the iPhone with the connector allowed on his phone; open each event with a Link to Google Calendar; shift clock widget (needs his rotation) can share the calendar later.

## 2026-12-18 20:15 Calendar widget: Kylar wants it SMALLER (one row high, medium size), same look: date at top, event color chips, titles up to ~16 chars ("Pawpaws birthday"), fonts/blocks much smaller than the large version. Live artifact "Family Agenda" is unchanged (large = 4 day columns, medium = agenda list). Tried compact 4 columns and day-rows in medium: widget builder checks refuse (min 13 pt text, all items must be reachable, rows 32+ tall). Next: ask in a fresh chat, try a medium with day rows (label + chips) in a List with 32 pt rows, 3 days per page.

## 2026-12-18 21:26 Kalshi 15-min "cockpit" (Kylar request)
- [ ] ONE-STOP live page (phone + desktop), second-by-second, with checkboxes to show/hide each signal, and a Live on/off switch (pauses the feeds to save battery). Plan: static web page (GitHub Pages, no keys) that opens Binance/Coinbase WebSockets directly in the browser. Signals: BTC price vs Kalshi target + countdown, 60 s average of price (settlement is the 60 s average of CF BRTI), momentum 10/30/60 s, order book imbalance, CVD (buy minus sell volume), perp funding/open interest/liquidations, VWAP + POC, Kalshi book. Note: artifacts cannot hold live connections (CSP blocks WebSocket/fetch), so it must be hosted outside an artifact.
- [ ] iPhone widgets cannot tick per second (iOS refreshes widgets on its own schedule, minutes). Widget = snapshot of cockpit state; Kalshi widget after that; both on one screen (two medium widgets stacked).
- Research sources: Kalshi help (15-min page has per-second chart + order book), Synth research (firms forecast 5-30 s ahead from order books, perps, liquidations; Binance leads), botforkalshi, oddsshopper.

- [ ] Cockpit: after Kylar tries it, fix what feeds fail; then iPhone widget snapshot (up/down lean) and a Kalshi widget; both medium, stacked. Live real-money buttons only after new Kalshi key + Kylar says go.

## 2026-12-18 Kalshi agent: copy the crowd (Kylar, voice)
- [ ] Build wallets v_prev, v_prev45, v_mom15, v_consensus in markets/sim.py (details in kalshi-research.md "What the crowd does"). Judge forward, not on old data.
- [ ] Shared signals.json on the Pi (same numbers as the Cockpit tiles) for the agent to read. Add the Cockpit's EMA/RSI/Bollinger/volume-spike as study inputs.
- [ ] Kylar sends TikTok / Discord / X links; Claude files each strategy in kalshi-research.md.
- [ ] Weekly scout task (scheduled) files new public findings.

- [ ] Recorder v2: order book and price every 1-2 s for ALL 15-minute markets (crypto, metals, oil), then lead-lag and lag tests (first job, Kylar 2026-12-18).
- [ ] Agent ON/OFF switch on the Cockpit (agent trades when on, Kylar trades when off).
- [ ] Jarvis internet-down alert (rules in pi-home-assistant.md). Needs: thermostat model, Hailo and Pi model for camera.
- [ ] Kylar to send creator links/screenshots (Ryo, Snoopy and Money Mikes, Bear Kitty).

## 2026-12-19 from the long voice session (Kylar)
- [ ] Cockpit v3: ME / AGENT tabs, practice vs live wallets with clear colors, log both sides' trades and compare (kalshi-ai.md).
- [ ] Jarvis alarm build: room alarms stored on satellites, snooze every 5 min until stopped, who-stopped log, owner-only stop, alarm health check, lamp follows owner, calendar-set alarms, night-before check (pi-home-assistant.md).
- [ ] Jarvis timers: announce which, repeat until loose acknowledgment.
- [ ] Do Not Disturb toggle; Blink announce plus doorbell live view; Blink health check and reconnect.
- [ ] Satellite rooms setup (Pis already bought): Warren, twins, master bedroom.
- [ ] Crew: boards, vault meter with $25 stop for the 7-day trial, new agents (Quartermaster, Designer, Hardware Engineer), conference room flow (architecture.md).
- [ ] Theme previews for Kylar to pick (warm glass / Apple-crystal fog / dark gold / city towers) then Designer applies.
- [ ] Kylar to send: thermostat model, Hailo and Pi model, Pironman model, hardware list, Warren's monthly school calendar photo, Sharee's alarm time, creator links.
- [ ] Voice name/face: pick a woman's name and voice later.
