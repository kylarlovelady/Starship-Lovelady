# To do (reorganized by owner on 2026-12-19; the full old list is in _todo-history-2026-12-19.md, nothing deleted)
Rule: open items only here. Finished items move to ## Done with the date. Dropped items go to _archive.md. Each agent also keeps its own board in memory/crew/. Room map: STARSHIP-MAP.md.

## Kylar (only you can do these)
- Buy the master bedroom + living room/kitchen hardware on Sat 12-20 from Tinker's list (memory/buy-list.md top section).
- Kalshi API key: ON HOLD by Kylar (12-19) until Ledger shows a semi-proven method; then he says "start Kalshi key".
- Pick a Starship theme when Muse posts the previews (warm glass / Apple-crystal fog / dark gold).
- Send: thermostat model, Hailo and Pi model, Pironman model, hardware list, Warren's monthly school calendar photo, creator links (Ryo, Snoopy and Money Mikes, Bear Kitty), TikTok/GitHub links in batches of about 5.
- SAFETY: F-250 pitman arm loose on the spline: torque to spec before driving; inspect front left noise (truck-project.md).
- Cell Wi-Fi unit: choose SIM (separate prepaid or connected-device line).
- Give Penny your Claude usage page figure now and then (for the $25 trial meter).
- Old decisions to confirm: ElevenLabs renewal (was due Nov 26), empty the janitor trash after a look in the Hub, encrypted off-Pi backup destination, OpenAI key "last used" check, router reservations.

## Ledger (Kalshi Office) - office file: crew/kalshi.md
- Judge the ladder wallets (lad_*) and the crowd wallets (v_prev100, v_prev45_100) after 100+ rounds; rerun the ladder backtest on exact book data once ~/market-data/book1s.jsonl has 2 days.
- Build v_mom15, v_consensus, timing/late-certainty/lag wallets; shared signals.json feed for the agent (same numbers as the Cockpit tiles).
- Recorder v2: all 15-minute markets (crypto, gold, silver, platinum/palladium, two oil) plus Polymarket 5-minute, every 1-2 s; lead-lag tests; crypto vs commodities.
- Agent ON/OFF switch and Cockpit v3: ME / AGENT tabs, blue practice vs red live wallets, log both sides and compare agent vs Kylar per round.
- After the new key: pull Kylar's Kalshi trade history and study how $20 became about $3,000.
- Stake ladder by confidence bucket (only raise stakes where proven on unseen rounds); maker study v3; time-of-day filters; fair-value model with the 60 s average.
- Research on a schedule: weekly scout task; creators' strategies (needs links); Reddit and private rooms are not usable.
- Real-money buttons on the Cockpit are built but gated; live trading stays OFF until Kylar says go.
- Later: iPhone widgets (Cockpit lean snapshot, Kalshi 15-min BTC widget, TradingView-style chart); widgets cannot tick per second.

## Echo (Jarvis Lab) - office file: crew/jarvis.md
1. Speed: move home speech-to-text off local Whisper (6.8 s for 8.8 s of speech) to the cloud; queue 211 measures it.
2. Wake word: stricter setting (0.9) only hears a yell; fix with better mic (ReSpeaker XVF3800), mic boost result, custom wake word later (a woman's name and voice, one setting).
3. Room alarms on each satellite, snooze every 5 min until stopped, who-stopped log, owner-only voice stop (speaker is on Sharee's side), health check before morning, lamp follows owner, calendar-set alarms, night-before check. Defaults: Kylar 3:00 am day shift / 3:00 pm night shift, Sharee 4:00 am, Warren 7:00 am Mon-Fri.
4. Timers (announce which, repeat until acknowledged), Do Not Disturb toggle, internet-down alert (living room only, 7 am to 7 pm, 10 min), voice learning, permissions per person.
5. Blink: announce notifications, doorbell live view and two-way talk on the bedroom screen, health check and reconnect.
6. Hue nicknames and lamps; thermostat stage 1 then 2 (model unknown).
7. Local AI project (HIGH PRIORITY): offline Wikipedia on the SSD, small local model for lights/timers/alarms, cloud only for hard or current questions; Warren gets answer plus why.
8. Jarvis Coach: rolling short audio buffer, judges false vs real wake-ups, short retention, no house audio kept.
9. Jarvis replaces Alexa: reminders (one-time and repeating), Spotify; iPhone Shortcuts (Hey Siri Jarvis, truck mode, find-my-phone shortcut, living-room universal remote widget).
10. Hub kiosk bits: reply pop-up font, home screen readability, screen saver, cursor line (hand to Muse if visual).

## Tinker (Workshop and hardware) - office file: crew/hardware.md
- Saturday buy list (master bedroom satellite: ReSpeaker XVF3800 + powered USB hub + cables; living room/kitchen mic and Pi) with checked prices; same setup in all 3 bedrooms, test one first.
- Hardware inventory and spare-parts shelf (3 dongle mics retired to the shelf); camera + IR for living room with the Hailo; storage plan (SSD on Pi 5 via USB works; satellites use SD); GPU cabinet idea for local AI; bedroom touch screen (dark OLED clock) and the 3D-printed screen + Pebble speaker enclosure.
- Living room build (compact PC, wall touchscreen Pi panel, calendar, PoE wiring): projects/living-room-build.md.
- Kitchen screen Pi (Pi 5, GeekPi 10.1 screen, printed case) and selling the case: projects/.
- Harden the Pi (stable power, NVMe boot, self-healing), cell Wi-Fi unit, Galaxy Note 20 Ultra repurpose, desktop PC cleanup/upgrade, Steam Deck, laser/CNC ideas.

## Muse (Design Studio) - office file: crew/designer.md
- Go over every Starship room for bugs (zoom glitches, clock/mic chip covering boards, tap highlight clipping, sample data still on crew boards, screen saver editor preview tiny, sprites cut off at the door) and fix.
- One cohesive theme across Starship, Hub, Cockpit, Kalshi and Jarvis pages; previews for Kylar to pick; Cockpit gets its own Home Screen icon.
- Connect the new rooms' boards to the agents' office files; plan agent seats and conference debates.
- Starship mouse navigation (drag/zoom on desktop), Hub layout editor bug (boxes jump when dragging), friendly activity view tweaks, security-office board (Pi health, Pi-hole, watchdog proof), Captain's Office project status board, tokens/spend safe.
- Research multi-agent visualizations (towers/city/floating boxes) as an alternative to the starship theme.

## Penny (Quartermaster) - office file: crew/quartermaster.md
- Run the 7-day trial meter (crew/vault.md): $25 stop, monthly projection, savings ideas, cheaper models for watch-only agents; audit ElevenLabs/Whisper/OpenAI spend.

## Security Office (Pi health, network) - Captain checks daily until a Security agent exists
- Pi-hole: confirm answering, pilot iPad then phones then TVs, name the 11 unnamed devices, per-device query history, alerts to Kylar's phone only.
- Net watchdog installed 11-05; confirm services in pi-status.md each morning.

## Captain (Claude) and Kylar - business and personal, no agent yet
- KDP: Lab Operator state, pen name, one repeatable process, journals for plant jobs (amazon-kdp.md).
- Lovelady LLC: one structure for all business ideas; freeze-drying, poly pellets research, 3D printing, selling the case (business.md, projects/).
- Truck: Expedition sensors + radio, F-250 SIM + dyno tune (truck-project.md).
- Shift-clock + calendar widget (needs rotation details), Dynamic Island wallet research.
- Memory housekeeping: keep this file and projects.md current; Librarian duties are the daily check's until a Librarian agent runs.

## Done
- 2026-12-19: Kylar answered Echo's alarm questions (others cannot stop his alarm, 5-min snooze up to 1 hour, stop button on the unit, no 15-min phone alert).
- 2026-12-19: Crew created: five real agents (Ledger, Echo, Muse, Tinker, Penny) running on schedules; vault and conference files; three new Starship rooms with boards and conference seats.
- 2026-12-19: Cockpit one-stop page built with fast Kalshi feed, live view, order book, trades, cross-checks, practice and gated real buttons, take-profit (queue 199-205).
- 2026-12-19: Kylar's multiplier ladder built as practice wallets (first 8 minutes of a round); first backtest lost money.
- 2026-12-19: Weekly Kalshi strategy scout scheduled. Order book recorder started (book1s.jsonl).
- 2026-12-19: Kalshi take-profit option added (Cockpit resting sell order).
- 2026-12-18: Google Calendar widget "Family Agenda" accepted by Kylar.
- 2026-12-18: Agent audit answered (see old list).
- 2026-11-07: Kalshi board with the full betting page first; Jarvis mic mute on the Starship.
- 2026-11-06: Notifications go to Kylar's phone only (Sharee gets none); Starship page loading fixed; per-second ticks found; sniper/close studies reviewed.
- 2026-11-05: Network watchdog installed; Jarvis voice server live; shared memory split into topic files; Pi pushes notes to the repo every 30 min.
- 2026-11-01: KDP identity verification; Bitwarden 2-step login and recovery code.
