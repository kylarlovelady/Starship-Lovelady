# Room alarms: design, and the Jarvis speed audit (Echo, 2026-12-19)
Owner: Echo (Jarvis Engineer). Status: DESIGN ONLY. Nothing here is built or deployed. Anything that changes how an alarm stops goes to Kylar first (see "Needs Kylar's yes" at the bottom). Kylar's wishes: memory/pi-home-assistant.md sections "Alarms, timers, rooms, permissions" and "Master bedroom + satellite hardware answers".

## Part 1: what exists today (read from voice/alarmd.py and the 12-15 install notes)
- alarmd runs in its own Docker container on the main Pi (port 8096, localhost only), saves to ~/voice-data/alarms/alarms.json (atomic write, fsync), reloads on start, rings an alarm up to 30 min late, runs without the internet, Home Assistant or the AI.
- It already has a `room` field on every item, but the Home Assistant agent (ha/custom_components/jarvis_hub/conversation.py) always sends room "main", so every alarm lives in the one hub room.
- Gaps against what Kylar asked for:
  1. Stop: ANY voice saying "stop" stops it. No owner check, no log of who stopped it.
  2. Snooze: default 9 minutes, only when the person says it. Kylar wants an automatic 5-minute snooze loop that keeps going until someone really stops it.
  3. Ring limit: an alarm rings 5 minutes and then just ends. Silent failure: a sleeper who slept through it gets no second try.
  4. An alarm more than 30 minutes late is skipped with only a log line, no alert.
  5. No owner on an item, so "lamp follows owner" and "owner-only stop" have nothing to work from.
  6. No health check before morning (speaker present, volume up, clock right, alarms match what the hub thinks).
  7. Only one speaker, one place. Nothing yet for satellites.
  8. A ringing alarm cannot hear "stop": the mic is on the same device. How "stop" is heard while it is loud is unsolved (see Part 3).

## Part 2: the design (one small, boring box per room)
Principle: each room's device is the source of truth for ITS OWN alarms and rings from its own clock. The hub (Pi 5) is the planner and the listener, not the thing that rings. If Wi-Fi, the hub, Home Assistant or the internet is down at 3:00 am, the room still rings.

**Per-room alarmd (same code, same container image, one instance per room)**
- Room ids: master, warren, twins, living (the hub). The device's own room id is in its env, so alarms for another room are never kept here.
- Item fields (adds to today's): owner (kylar / sharee / warren / any), room, snooze_min (5), volume, sound, set_by, set_at, `version`.
- Ring state machine, replaces the plain 5-minute ring:
  - RINGING: beeps loud, escalating volume over the first 60 s up to the room's set volume.
  - No stop for 5 minutes: auto-SNOOZE 5 minutes, then RINGING again. Repeat until stopped, up to 90 minutes, then give up AND alert (never end silently).
  - STOPPED only by an allowed stopper (below). Every transition is appended to a local log with time and who/what caused it.
- Sync hub -> room: when an alarm is set or changed the hub POSTs the whole item list for that room (with a version number) to the room's alarmd over the tailnet/LAN. The room acks with the version and a hash. The hub retries until acked and shows "not synced" in the health check. A room that is offline keeps ringing what it already has.
- Time: each room device must be NTP-synced; the health check reads `timedatectl`. A wrong clock is the one thing that can silently break "stored on the satellite".
- Spoken setup stays on the hub: the speaker hears the request, the hub's alarmd parser understands it ("Warren's room at 6:30", "Kylar's alarm 3 am"), then pushes to the target room. Anyone in the house can set an alarm for anyone (Kylar's rule); only the owner can stop it.

**Stop rules (owner-only, the heart of it) PROPOSED, needs Kylar's yes**
- Who may stop or snooze: the item's owner (voice recognised by voiceid.py), a physical button on the room unit, or the Cockpit/phone. Parents can always stop a child's alarm; a child cannot stop a parent's.
- Voice ID is a number match, not a recording. If it matches the owner: stop. If it clearly matches someone else: keep ringing, say once "Only Kylar can stop this one", and log it. If unsure: keep ringing and ask "Is that Kylar?" (yes from the owner's voice stops it).
- Alerts: if somebody else tries to stop Kylar's alarm, send a phone notification to Kylar only (as the notification rule requires) and put it in the morning brief with the time and who.
- Master bedroom: the unit sits on Sharee's side. So Kylar's alarm is loud enough to reach his side (volume test during the health check), his lamp comes up slowly through HA/Hue, and Sharee's own 4:00 alarm uses her lamp. Her alarm: 5-minute snooze loop fits her habit of snoozing to about 4:15-4:20.

**Health check (the thing that catches failure early)**
- Runs every 15 minutes during the day and at fixed times before each real wake time: 10 pm and 1 am for the 3:00 am alarm. Per room it checks: unit reachable and heartbeat fresh; speaker device present; volume not zero; clock synced; stored alarms hash equals the hub's; next alarm time and owner; ring test status (a silent or very short low-volume tone check, not a loud beep at night).
- A failed check is announced to Kylar's phone right away, with the room and the reason, while there is still time to fix it (never "I found it at 3 am"). The morning brief lists next-day alarms per room and who stopped what.

**Lamp follows owner**: the room unit does not need Home Assistant to ring. The hub asks Home Assistant to raise the owner's Hue lamp ("Kylar's lamp" / "Sharee's lamp", labels to be confirmed in the Hue app) over about two minutes before the ring and stops when the alarm is stopped. If the lamp call fails the alarm still rings.

**Defaults** (from Kylar): Kylar 3:00 am day shift / 3:00 pm night shift; Sharee 4:00 am work days; Warren 7:00 am Mon-Fri, school days off from the monthly calendar photo, he can cancel by voice. If tomorrow is a work day and no alarm is set, Jarvis says so quietly when the bedroom lights go off.

## Part 3: hard problems and honest unknowns
- A Pi Zero 2 W cannot run Whisper or a voice-ID model well. So "who said stop" needs the hub: while an alarm is RINGING the room streams short clips to the hub (voice ID + words), and a loud speaker will swamp the mic (no echo cancellation yet; the ReSpeaker idea in the hardware answers has hardware echo cancelling). Until that works, a physical button on the unit is the dependable owner-only stop for a loud alarm. Needs a test with the real speaker before promising voice stop.
- If voice ID is unreachable (hub down) who may stop? Choices: anyone can stop with the button only, voice stop disabled (my recommendation: keep ringing until the button or the owner's phone). Kylar to pick.
- Pi Zero Wi-Fi reliability at 3 am: that is the reason for local storage plus a heartbeat check.
- Sound on three Pebble speakers: loudness for Kylar's side must be measured, not guessed.

## Part 4: build order (each step small, tested, one at a time)
1. alarmd v2 on the HUB room only: new fields, ring state machine, event log, tests with `alarmd.py test` and a fake clock; py_compile. Does NOT change who can stop until Kylar approves; ships with today's any-voice stop plus the 5-minute snooze loop only if approved.
2. Hub sync API (POST /sync with version and hash, GET /state) and the health check page/report; run it against the hub's own room.
3. Master bedroom unit: same image on the first Pi Zero 2 W, button stop, heartbeat, ring test.
4. Voice ID stop path and the "someone else tried" phone alert.
5. Lamp, brief entries, Warren and twins rooms.
Step 1 is the next code chunk once Kylar answers the questions below.

## Needs Kylar's yes (also listed in memory/crew/jarvis.md under Waiting on Kylar)
1. OK to change the ring so an unstopped alarm snoozes 5 minutes and rings again, up to 90 minutes, instead of ending after 5 minutes? (Changes how alarms stop, so I do not build it without your yes.)
2. Owner-only stop by voice: OK as designed (others cannot stop it, phone alert to you if they try)? And if voice ID is not available, may a button on the unit stop it? 
3. Do you want an extra phone alert if an alarm is still unstopped after 15 minutes?
4. Confirm exact lamp names in the Hue app.

## Part 5: Jarvis speed audit (home pipeline), with what is known and unknown
Pipeline today: wake word (openWakeWord, Docker) -> Wyoming satellite records -> speech to text (local Whisper `base-int8` on the Pi CPU) -> HA custom agent jarvis_hub: alarmd first (4 s cap), else the phone brain /ask (OpenAI gpt-4o-mini, no streaming) -> ElevenLabs voice through HA TTS -> satellite plays.

Measured (12-15, queue 181/176): local Whisper took 6.8 s for an 8.8 s clip ("What time is it?"). The brain answer takes 2.2-3.3 s (conversations.jsonl llm times). ElevenLabs time not yet measured. So a home reply costs roughly 6.8 + 3 + TTS + playback start = 11 s or more, against about 2 s on Alexa.

Findings:
1. The clip for a four-word question was 8.8 s long. Whisper time grows with clip length, so most of the 6.8 s may be the satellite recording a long tail of silence (end-of-speech wait too long, or noise keeping it open after the mic boost on 12-18). Queue 212 prints the lengths of the last 12 clips and the satellite flags to confirm.
2. Local Whisper on the Pi CPU is slow even for short clips. Cloud speech-to-text is already configured in HA (stt.openai_stt, stt.openai_whisper, stt.elevenlabs_speech_to_text scribe_v2). Queue 211 times the cloud path on the same clip.
3. The HA path waits for the whole answer, then the whole voice. The phone path streams sentence by sentence (built 11-05). Whether HA's Assist pipeline can stream the agent's reply into TTS in HA 2026.10 is UNVERIFIED (research next run: HA release notes and the Assist pipeline docs).
4. Fast paths: timers/alarms already skip the AI. Lights should too (HA's built-in intents answer in well under a second); a "local first, cloud only when needed" rule is the same idea as the local AI project.
Order of fixes: (a) shorten end-of-speech wait; (b) cloud STT; (c) streaming reply to TTS if HA supports it; (d) lights/time/date as local intents; (e) re-measure after each one with the same timing script.

"It has to work" checklist vs Alexa (home): wakes on a normal voice (last mic boost untested by Kylar); hears the whole sentence; replies in under ~3 s for simple commands; alarm and timer ring with no internet; lights; thermostat (not connected yet); Spotify (not connected yet); no false wake-ups; no talking over; clear who-stopped log. Items 1-5 are testable by queue; the rest wait for devices.

## Kylar's answers (voice, 2026-12-19 12:31)
- Q (owner-only stop, someone else says stop): DECIDED. The alarm KEEPS RINGING and says once "Only Kylar can stop this one" (not a snooze for her). Logged and phone alert to Kylar. Still open: question 1 (snooze loop), the no-voice-ID fallback, and the 15-minute extra alert.
- Q1 (snooze loop): DECIDED. Snooze is 5 minutes every time; an unstopped alarm rings again every 5 minutes for up to 1 HOUR (not 90 min). Open: no-voice-ID fallback, extra phone alert at 15 minutes.
- Q2 (no voice ID): DECIDED. A physical button on top of the printed unit (screen + Pi + speakers in one case) can stop the alarm when voice ID is unavailable. Tinker: add a button (GPIO or USB) to the enclosure design and the buy list. Open: extra phone alert at 15 minutes.
- Q3 (extra phone alert after 15 min): DECIDED NO. Button style left open for the design stage (flip cover, arcade button, guarded toggle; must need a deliberate move so Sharee cannot half-asleep kill his alarm). ALL FOUR ALARM QUESTIONS ANSWERED: Echo may build alarmd v2 step 1.
