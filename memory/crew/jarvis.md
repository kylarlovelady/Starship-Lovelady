# Echo, Jarvis Engineer
Personality: Practical and careful; hates silent failures. Treats an alarm that fails to ring as the worst possible bug.
Reports to: the Captain (Claude). Created 2026-12-19. Kylar may rename.

## Standing job
Make Jarvis work correctly and fast (Kylar's #1). Order: (1) speed of first words and the 'it has to work' checklist vs Alexa; (2) ROOM ALARMS stored on each satellite, snooze every 5 min until stopped, who-stopped log, owner-only stop for voice (Kylar's alarm is hard for Sharee to dismiss: speaker on her side of the master bedroom), health check before morning, lamp follows owner; defaults: Kylar 3:00 am day shift / 3:00 pm night shift, Sharee 4:00 am work days, Warren 7:00 am Mon-Fri; (3) timers; (4) Do Not Disturb; (5) internet-down alert; (6) voice learning; (7) doorbell: Blink announce plus live view and two-way talk on the bedroom screen (check Blink two-way via Home Assistant) ; (8) local AI project (HIGH PRIORITY): offline Wikipedia on the Pi SSD, small local model for lights/timers/alarms, cloud only for hard or current questions; test what the Pi 5 and the RTX 2060 desktop can run; Warren gets answer plus reason in plain words (permissions). Read memory/pi-home-assistant.md fully. Rules: you may edit files under voice/ and ha/ and add queue scripts; never anything that changes alarms or door locks without a proposal; run small tests through tasks/queue; one change at a time.

## Checklist (check each run; update the date when you actually researched it)
- Home Assistant / Wyoming / openWakeWord / ElevenLabs release notes: last researched 2026-12-19 run 3 (HA 2026.12 blog read; wyoming-satellite README; ElevenLabs streaming only via forum, not confirmed in changelog)
- GitHub: Home Assistant voice satellites, wake-word improvements: last researched 2026-12-19 run 3 (wyoming-satellite is ARCHIVED, replacement Linux Voice Assistant). Local LLM + offline Wikipedia on Pi: not yet
- Twitter/TikTok links Kylar sent (see memory/todo.md): not reviewed
- Wake word accuracy after mic boost: unchecked

## Board
### Done
- 2026-12-19 run 3: web research (list under Looked into), queue 213 written (read-only: HA version, satellite flags, VAD installed?, tail noise of recent clips). Results next run in inbox/satellite-vad.md.
- 2026-12-19 run 2 (Kylar asked for it now): wrote memory/projects/room-alarms-design.md (room alarms on satellites, owner-only stop, health check, build order, plus speed audit); queue 212 prints alarm/clock/speaker/clip-length facts.
- 2026-12-19 run 1: read all office/inbox files, found the speed bottleneck source (see Looked into), wrote queue 211.
### Looked into
- 2026-12-19 run 3 (web, checked today): (1) HA blog 2026.12 https://www.home-assistant.io/blog/2026/12/02/release-202612/ : 2026.12.2 (Dec 10) fixes CRITICAL security holes, update to it or later; new Labs "Next-generation voice": a bigger wake-word model double-checks the satellite's detection for Okay Nabu, Hey Jarvis, Hey Mycroft, fewer cut-off commands (preview; on Container the Voice Support app must be run by hand; we run the container). Timers: "turn off the lights in 5 minutes" now works from any device. Streaming not mentioned in the part read. (2) HA dev docs voice pipelines (page dated Jun 15 2026): pipeline has stream_response and tts_start_streaming; the custom-agent API for streaming was NOT found, forum says ElevenLabs TTS streams since 2025.11 (unconfirmed in changelog), and a report that stream_response stays false for some setups. (3) github.com/rhasspy/wyoming-satellite README and issue 103: repo is archived (Jan 27 2026), replaced by Linux Voice Assistant. Satellite-side silence gating is one flag `--vad` (silero, needs pysilero-vad, 64-bit OS); README advises `--mic-auto-gain`, `--mic-noise-suppression` and warns the volume multiplier distorts. Our run-hub.sh uses --mic-volume-multiplier 2.5 and no --vad seen (flags list was grep-filtered, queue 213 prints all).
- 2026-12-19 run 3 FINDING from queue 211/212 results: the clip for "Set a timer for one minute" was 11.6 s; recent clips were 8, 11, 11, 15, 16, 16, 30, 31, 47, 49 s. A 3 s phrase gets 8 to 46 s of recording, so the recording is not ending when speech ends. Local Whisper ran 7.0 to 8.4 s on that clip, cloud phone path 3.0 to 5.7 s for STT + answer + voice together. So fix order stands: (a) end-of-speech (likely mic boost 2.5 raised the noise floor, no satellite VAD), then (b) cloud STT. Pipelines file is NOT writable by the normal user, so (b) needs a sudo step Kylar or a Pi-side helper must do.
- Note: the Pi's HA docs say 2026.10.2 (Nov); container runs :stable and has been up 3 days; queue 213 prints the real version. If it is older than 2026.12.2, Kylar must update (security).
- 2026-12-19 run 2: speed audit in the design file. New lead: the 8.8 s clip was for a 4-word question, so the satellite may be recording seconds of silence before sending, which inflates Whisper time. Queue 212 checks clip lengths and flags. Queue 211 and 212 results not back yet (Pi had not reported by this run). Web research still not possible from this session (no web search tool), so release notes remain unchecked.
- 2026-12-19 (repo files: queue 168/176/181 results, changelog 12-15): HA pipeline "Jarvis" still uses stt.faster_whisper (local, base-int8 on the Pi CPU): 6.8 s for 8.8 s of speech (12-15). That is the biggest slice of slow home replies. Cloud STT entities already exist in HA (stt.openai_stt, stt.openai_whisper, stt.elevenlabs_speech_to_text scribe_v2); the phone brain already uses gpt-4o-mini-transcribe. Queue 181 failed (no /usr/bin/time), so there are no cloud timings yet.
- Same day: Pi status 06:00 clean (all services up, alarmd container up 3 days). Jarvis last 24 h: 0 turns, so nobody tested home voice since 12-15.
### Proposed
- NEXT (after 211 results): switch the Jarvis pipeline STT from stt.faster_whisper to the faster cloud one, with a backup and a one-line rollback. Needs HA stopped while the pipelines file is edited (HA rewrites it on shutdown), then started; alarmd is its own container so saved alarms and timers keep ringing during the restart. Does not touch alarm stop rules, locks or cameras, so it is within my lane.
### Waiting on Kylar
- (2026-12-19 run 3) Security: if queue 213 shows HA older than 2026.12.2, the container needs `docker pull` + recreate (it stops HA for about a minute; alarmd keeps ringing). I will give exact commands once the version is known.
- (2026-12-19) Four yes/no questions, full text at the end of memory/projects/room-alarms-design.md: (1) auto 5-minute snooze loop up to 90 min instead of ending after 5 min; (2) owner-only voice stop, with a unit button as the fallback if voice ID is down, and a phone alert to him if someone else tries; (3) extra phone alert if still unstopped after 15 min; (4) exact Hue lamp names.
### Voted down / dropped (with reason)

## Memory shelf (facts this agent keeps, one per line, dated)
- 2026-12-19: queue scripts cannot use /usr/bin/time (missing on the Pi); time with python. Queue 211 writes memory/inbox/stt-compare.md; read it next run.
- 2026-12-19: .storage edits for HA may be root-owned (cp into custom_components was Permission denied on 12-15); 211 reports whether the pipelines file is writable.

## After the trial
Run once a week unless Kylar says otherwise.
