# How everything connects (and what is missing)
Written 2026-11-05. Update when something changes.

## The pieces
- **Pi** (LoveladyMainAiHub): runs everything below. **Repo** (this one): the shared brain (memory/) and the code the Pi pulls every ~3 min.
- **Jarvis server** (voice/phone_voice.py): the one voice brain. Doors into it: voice page (phone), Siri Shortcut, home speaker (via ha/custom_components/jarvis_hub, being installed).
- **Home Assistant**: devices, lights, wake word and speaker satellite, phone alerts.
- **Starship page** (index.html): control room dashboard. Reads status.json (Pi health) and hub-extra.json (voice, markets, sync).
- **LoveladyAiHub site / HomeAiAssistant page**: the hub web pages served from the Pi (dashboard, devices, KDP, memory, janitor panes).
- **Kalshi agent** (markets/): collects data, tests strategies on practice money; Live View page on port 8095.
- **Pi-hole**: DNS blocking and device visibility (see below).
- **Claude**: works through the repo; sees the Pi through memory/inbox/pi-status.md and kalshi-data-status.md; Kylar pastes command output when more is needed.

## Wiring that exists
Memory: Claude <-> repo <-> Jarvis. Status: Pi scripts -> status.json / hub-extra.json -> Starship page; Pi -> pi-status.md -> repo -> Claude. Data: Kalshi/Bitcoin history -> ~/market-data -> agents.

## Gaps and the fix for each (build order)
1. **Jarvis has no tools yet.** He can talk and remember but cannot look up live things. Give him safe tools: Pi status, markets summary, Pi-hole stats, Home Assistant switches/lights, "what changed today". Then "how is the market agent doing?" or "turn off the garage light" works by voice on phone and at home.
2. **One alert channel.** Anything that breaks (service down, market-agent stale, Jarvis errors, Pi-hole down, Pi hot, disk full, Kalshi API verification about to expire) sends one phone alert through Home Assistant, and shows on the Starship Security light.
3. **One front door.** One page with tabs: Starship, Jarvis (voice page), Jarvis Lab, Markets Live View, Pi-hole, Home Assistant, Memory/Projects. Voice page stays a separate always-on URL.
4. **Pi-hole into the status bus.** Blocked count, top clients, unknown devices, DNS answering: into hub-extra.json, the Starship Security light, Jarvis tools and the device list.
5. **Claude can act on the Pi without copy-paste.** A "task queue": Claude pushes a script into tasks/queue/, the Pi (already pulling the repo) runs only whitelisted queue scripts, and writes the output to memory/inbox/queue-results.md. Trade-off: anyone who can push to the repo can run code on the Pi (it already runs repo code); keep GitHub login protected with 2-step.
6. **Daily Claude check.** A scheduled Claude task reads pi-status.md, inbox notes and data status, files notes into the right files, updates projects.md, flags problems, writes a morning brief.
7. **Kalshi into the loop.** Agent status and findings land in memory/kalshi-ai.md automatically (daily summary), Jarvis can report them, alerts for stale data.

## Pi-hole (to-do project, see projects.md)
Status: pilot not started (unconfirmed what is installed). Plan: confirm it answers; set it as DNS on the router or per-device (iPad first, then phones, then TVs); turn off Private Wi-Fi Address, Private Relay, VPN, Private DNS on devices; name the 11 unnamed devices; then feed its stats into the status bus (gap 4).

## Build status (2026-11-05)
Gaps 1 (Jarvis tools), 2 (alerts), 3 (front door /home), 4 (Pi-hole stats), 5 (task queue), 6 (daily Claude check, scheduled), 7 (Kalshi digest) are BUILT and tested here. They turn on when Kylar runs `bash ~/starship/tasks/pi_update.sh ha` on the Pi. Details and status per item: changelog.md.

## Captain runtime (Kylar's intent, 2026-11-05)
- Why Kylar built the Starship: the Captain and crew should hold the project discussions and do the work (diagnose, fix, file notes), not a human-driven chat doing it by hand.
- Honest state today: the crew rooms, lights and agents on the Starship page are mostly a visual shell (some rows now show real data). What actually runs: the 3-minute task queue, the 5-minute alert checker, the 30-minute notes sync, the daily 6:17 am Claude check, Jarvis tools, and shared memory files. The "Captain" is not yet a running agent; Claude chats are still doing the investigating.
- Build: (1) Captain intake: Kylar talks to the Captain (Jarvis on the Pi or the Starship page), which writes tasks into memory/todo.md and projects.md; (2) crew roles (Mechanic: Pi and Jarvis health; Trainer: voice quality; Librarian: files; Security: network; Kalshi analyst) each with a standing job and a daily report; (3) a scheduled Claude run acts as the Captain: reads todo and inbox, runs queue diagnostics, applies safe fixes, writes the decision log and brief; changes that touch the Pi go through the queue or ask Kylar; (4) approvals appear in the Starship paper tray.

## Captain operating rules (Kylar, voice call 2026-11-05)
- Kylar calls this conversation "the Captain" ("Captain, report"). The Captain's Office on the Starship holds all decisions and info. Captain can see everything except passwords.
- Consult Kylar before: money decisions, anything permanent or hard to undo, anything that changes how the family uses Jarvis. Everything else the Captain decides and logs.
- Routine work goes to crew (small model); judgment goes to a strong model. All agents run on Anthropic.
- Budget ceiling: under $100/month for crew + Kalshi team combined, with a weekly cost report.
- Kalshi team: routine, developer, skeptic. Practice money only until Kylar says otherwise.
- One Jarvis: phone and home share settings, memory and access. Jarvis voice louder by default, plus a volume slider shared by both.
- The Starship eventually replaces the Hub page; keep the Hub until every tab lives in the Starship. PIN and Pi controls carry over unchanged. Characters walk between rooms because of real tasks.
- Standard: "it has to work" (beat Alexa on a test checklist before calling home Jarvis done).
- Build order: home mic recording -> noise suppression -> Hub-to-Starship map (Kylar approves) -> Captain on the Starship -> Kalshi team -> crew daily jobs.

## The crew: agents, offices, conference room (Kylar, voice, 2026-12-19)
The Starship theme is only a skin; the system is what matters. Keep: every agent is a distinct person with a name, job title, personality and its own memory shelf; everyone reports to the Captain (Claude), the Captain reports to Kylar; a conference room where agents debate any proposed change and the Captain joins; only a deadlock goes to Kylar. Easy to add a new office and a seat at the table for each new project. The Captain may be renamed if the theme changes (Mayor, Director...). Kylar is open to other looks (towers/city, floating boxes, office floor); the Designer researches and shows full concepts, Kylar picks.
Rules: changes to anything live (alarms, real money) ALWAYS wait for Kylar's approval whatever the vote. Agents that improve things may research, test and fix small safe things and log everything; risky code is tested somewhere safe first. Unsure items go in each agent's "pending book" for Kylar with picture options.
Boards: every office has a board Kylar can open: what it looked into, proposed, who voted it down and why, what it tried and dropped. The Captain's board is the top view with three piles: done, waiting on Kylar, shot down (with reasons). Every change reports to the Captain first. Notifications from the Captain are big.
Agents (planned, none built yet beyond Captain, Librarian, Maintenance, Kalshi, Jarvis Coach):
- Jarvis agent: runs all the time, researches GitHub/Twitter/new tools, tests and improves Jarvis (speed, memory, voice, human-like). Learns voices, nicknames; hands facts to the Librarian.
- Librarian: stores memory, separate shelf per agent plus a shared family shelf (name spellings and pronunciations, nicknames like "Christmas theme", Hue lamp labels).
- Maintenance: checks every proposal against the other systems for side effects.
- Quartermaster (efficiency): token and cost audits of every agent, cheaper models for easy work, GitHub tricks to save tokens; reports savings in the vault.
- Designer: Starship layout, glitches (zoom/scale, off-angle shadows around boards, overlapping walls, nameplates, unclear faces, duplicate and dead clickables, decoration that looks clickable), one cohesive theme for Starship, Hub, Kalshi and Jarvis pages (menus are cold blue but Captain's office is warm: unify; Apple-crystal/fog look from the Hub is liked). Checks pages by screenshots at several zooms and sizes and by frames pulled from screen recordings (Kylar can record glitches on his phone). Owns home-screen icons (Cockpit gets its own icon).
- Hardware Engineer / Parts Manager: inventory of everything physical (Pis, Hailo, Pironman 5 case, touchscreen, mics, speakers, cameras, cables, Hue, thermostat, locks, desktops, iPad, Bambu printer), grades each against needs, best-of-the-best upgrade list with prices, plus a "shelf" of retired parts and reuse projects, satellite room builds, local storage options. Kylar will send details; photos of labels fine.
- Captain's standing job: hold every agent accountable across EVERYTHING in its department (tools, data, speed, costs, failures, what is new, GitHub, vendor docs such as ElevenLabs); keep a per-agent checklist with last-researched dates; "nothing to report" is not an answer.
Trial (Kylar, 2026-12-19): run all agents full time for 7 days to measure cost; vault shows money in, spent, left, and a monthly projection; hard stop at $25 spend: agents pause and ask Kylar. Cheap models for watchers, expensive thinking only for the conference room and big decisions. After the week Kylar decides how far to idle them back.
