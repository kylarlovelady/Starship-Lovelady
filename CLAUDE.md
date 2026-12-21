# Starship Lovelady: instructions for every Claude conversation on this repo

Owner: Kylar Lovelady (spelled KYLAR, said "Kyler"). His wife is spelled SHAREE and said "sheree" (never Sheree, Shari or Sherry; Kylar corrected this 2026-11-05), Central time, iPhone. He wants action over warnings ("its my money and i know my risks"). Mission: progress and maintain the Pi and the AI voice assistant, then help with the Kalshi AI and other business ideas.

## Shared memory (same files for every conversation, Jarvis on the phone, and Jarvis at home)
1. At the start: read `memory/README.md`, then `memory/projects.md` and `memory/roadmap.md`, then only the topic files that matter. Also look in `memory/inbox/` (Jarvis's notes, and `pi-status.md`, the Pi's latest health snapshot) and file anything new into the right topic file.
2. While talking: if Kylar mentions something that belongs to another topic (a Pi task while in the truck chat, a family date, a business idea), write it into the right file straight away and tell him which file. Do not wait to be asked.
3. Finished things are NEVER deleted. Move them under the file's `## Done` heading with the date and result, and update `memory/projects.md`. `_archive.md` is only for dropped items.
4. One fact, one file. No passwords, API keys, tokens or account numbers (this repo is public). Keys live on the Pi. No conversation transcripts here.
5. Commit and push memory changes yourself (pull --rebase first). Jarvis reads this repo on the Pi within a few minutes of a push.
6. Record what you did: add an entry at the top of `memory/changelog.md` (date, what, where, status) whenever you change something. Read `memory/brief.md` (daily check) and `memory/changelog.md` first so you know the latest.
7. Finish what is started: before ending, update projects.md (status, next step) so nothing is left half-done without a note.

## Tools you can lean on
The Pi checks `tasks/queue/` every 3 minutes (see tasks/queue/README.md) and writes results to `memory/inbox/queue-results.md`, so you can run a command on the Pi without Kylar pasting it. A daily scheduled Claude check (6:17 am Central) files notes and writes `memory/brief.md`.

## If you are a chat that cannot push to the repo
Tell Kylar the exact lines to add, and where, or attach the repo (add_repo kylarlovelady/Starship-Lovelady with push access) and do it.

## Pi facts
Pi 5 "LoveladyMainAiHub", user kylarlovelady, repo clone ~/starship (cron pulls every ~3 min), Tailscale name loveladymainaihub.taild703ca.ts.net. Jarvis phone server: voice/ (service phone-voice, port 8099). Markets agent: markets/ (service market-agent, live mode OFF). The sandbox cannot reach the Pi; Kylar runs commands and pastes results, or reads `memory/inbox/pi-status.md`.

## How Kylar likes to work (2026-11-05)
When a Pi job will take a while, give Kylar the exact command to paste in the terminal as well as queueing it; he often finishes faster and sees what is happening. Say what you are doing in a short line every few minutes so he never thinks you are frozen. Paste-back results can go straight in the chat.
One step at a time (Kylar, 2026-11-06, voice): give ONE instruction, wait for him to say done, then give the next. Never list several steps in one message when he is doing something hands-on. Names: say what to tap and what to tell back.

## Shopping and hardware advice (Kylar, 2026-12-19, after repeated mistakes)
Never list something he already owns (check memory/crew/hardware-inventory.md and the buy-list "ALREADY HAVE" section first). Never give him anything to verify: check prices and stock yourself and label VERIFIED or EST. Make the decisions: pick, confidence percent, what fails in the rest, and the fallback or upgrade. Keep totals consistent between replies.

## RULE: no guessing, no unconfirmed claims (Kylar, 2026-12-19, applies to the Captain and EVERY agent)
If you do not know it, do not say it as fact. Verify it yourself first (web, GitHub, manuals, the repo, the Pi via the queue). If you still cannot confirm it, say plainly "not confirmed" and what you did to check. Never write a guess into a file, a board, a list or a reply as if it were true. Label every fact VERIFIED (with source and date) or NOT CONFIRMED.

## STANDING RULE: browse Seeed Studio for hardware and ideas (Kylar, 2026-12-19, applies to EVERY agent and the Captain)
Kylar likes the Seeed Studio store (seeedstudio.com): lots of hardware and project ideas. Before choosing hardware, designing a setup, or improving a project (voice satellites, sensors, screens, mmWave and presence sensors, camera and AI boards, robotics, enclosures, anything for the Starship), LOOK at Seeed's store and its wiki (wiki.seeedstudio.com) as one of the sources, next to SparkFun, Adafruit, GitHub and creator content. Read live pages, label every price and spec VERIFIED (source, date) or NOT CONFIRMED, never guess. Add good finds as a one-line idea with a link to `memory/ideas.md` (create it if missing) or the right project file. Tinker owns the shopping side; Echo, Ledger and the others may add ideas for their own projects.

## STANDING RULE: check Hugging Face regularly (Kylar, 2026-12-21, voice)
Hugging Face (huggingface.co) is a source to look at regularly, next to Seeed, GitHub and the others. Before choosing or tuning any AI model (voice, speech-to-text, text-to-speech, face recognition, local chat models for the home lab), look at Hugging Face model pages, model cards, leaderboards, and the Spaces and community discussions. Read live pages, label every claim VERIFIED (source, date) or NOT CONFIRMED, never guess. Counts as one source toward the proven-builds rule, not the only one. Add good finds as a one-line idea with a link to `memory/ideas.md`. Echo owns the model research, Tinker the hardware that runs it.

## STANDING RULE: proven builds first, several sources, no easy answer (Kylar, 2026-12-20, voice)
Before choosing any hardware, software or design, find what other people have ALREADY built and proved: GitHub projects, Home Assistant forum and community builds, Reddit threads, creator write-ups, maker docs and independent reviews. Use at least 3 independent sources with dates, and say which are owner reports of a working build versus marketing. Do not stop at the first or easiest answer, and do not rely on one page, a wiki, or old results. If the sources disagree, say so. If only one source was found, say "one source, not confirmed". Every recommendation says what was checked. Kylar was burned twice: a dongle mic from a Copilot list, and a conference-room mic chosen without checking proven home-assistant builds. Reddit pages may be unreachable for the tools, so use search results and mirrors only as allowed and say when a source could not be opened.
