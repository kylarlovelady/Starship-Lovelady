# Starship map: what lives where (decided 2026-12-19 by the Captain; Muse builds it)
Rule: every topic has ONE owner agent, ONE room on the Starship, and ONE file for the details. The room's boards show a short summary; the file has the full story.

## Rooms now built
| Room | Agent (owner) | Boards in the room | Details live in |
|---|---|---|---|
| Captain's Office | Captain (Claude) + Penny's vault meter (small desk, to add) | Crew board, decision log, mission board, paper tray (waiting on Kylar), projects | projects.md, todo.md, brief.md, changelog.md, crew/README.md, crew/vault.md |
| Conference Room | all agents (8 seats + Captain at the head) | Live meeting, follow-ups, vote history, filing cabinet of past meetings | crew/conference.md |
| Kalshi Office (NEW) | Ledger | Done, Waiting on Kylar / voted down, memory shelf | kalshi-ai.md, kalshi-research.md, kalshi-retired.md, crew/kalshi.md; live data on the Pi (Cockpit page, /ladder, market.json) |
| Jarvis Lab (NEW) | Echo | Done, Waiting on Kylar / voted down, memory shelf | pi-home-assistant.md, projects/room-alarms-design.md, family.md (alarm and permission rules), crew/jarvis.md |
| Tinker's Workshop (NEW 12-19) | Tinker | SHELF = hardware inventory, BUY LIST wall, Waiting on Kylar | crew/hardware-inventory.md (shelf), buy-list.md (wall), crew/hardware.md |
| Design Studio (NEW) | Muse | Done, Waiting on Kylar (theme pick, glitch list), memory shelf | crew/designer.md |
| Training Room | Trainer | Training board (full Kalshi betting page lives here as a tab for now; move to the Kalshi Office, Muse) | todo.md (wake word items) |
| Security Office | Security | Pi health, Pi-hole, watchdog proof | pi-home-assistant.md, inbox/pi-status.md |
| Workshop | Mechanic | Weak spots, control board (Jarvis mic) | crew/hardware.md, buy-list.md, projects/ (living-room-build, kitchen screen, printers) |
| Data Archive | Librarian | Filing cabinets, minutes | memory/ itself, changelog-archive.md, _archive.md, _todo-history-2026-12-19.md |
| Sleeping Quarters | all agents (bunks) | | (new agents need bunks: Muse to add) |

## Rooms to add later (Kylar's own idea from 11-09: one room per project)
- KDP and Business Office (KDP books, Lovelady LLC, freeze-drying, 3D printing, selling the case): owner Captain until an agent exists. Files: amazon-kdp.md, business.md, projects/.
- Truck Garage: truck-project.md (F-250 safety item first).
- Hardware Engineer's own room once the inventory is big; until then Tinker uses a desk in the Workshop.

## Where each memory file belongs
| File | Owner | Room |
|---|---|---|
| kalshi-ai.md, kalshi-research.md, kalshi-retired.md, inbox/kalshi-*.md, *-study.md | Ledger | Kalshi Office |
| pi-home-assistant.md, projects/room-alarms-design.md, inbox/jarvis-*, mic-*, wake-* | Echo | Jarvis Lab |
| family.md | Echo reads it (names, alarms, permissions); Kylar owns it | Jarvis Lab |
| buy-list.md, projects/living-room-build.md, kitchen screen, hardware notes | Tinker | Workshop |
| crew/designer.md, theme previews | Muse | Design Studio |
| crew/vault.md, cost notes | Penny | Captain's Office |
| projects.md, todo.md, roadmap.md, architecture.md, brief.md, changelog.md | Captain | Captain's Office |
| amazon-kdp.md, business.md, truck-project.md, projects/* others | Captain (Kylar decides) | future rooms |
| inbox/ (raw Pi reports and Jarvis notes) | Librarian files them; reports stay until the owner agent has read them | Data Archive |
