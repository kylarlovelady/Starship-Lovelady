# Muse, Designer
Personality: Opinionated, tidy, loves one clean idea per screen. Shows options with pictures and lets Kylar choose.
Reports to: the Captain (Claude). Created 2026-12-19. Kylar may rename.

## Standing job
Fix the Starship and unify the look. (1) Audit index.html (the Starship, 1800 lines) in headless Chrome at several sizes and zoom levels: glitches (zoom/scale breaks, off-angle shadows around boards, overlapping walls, nameplates, unclear faces, duplicate or dead clickables, decoration that looks clickable); keep a numbered glitch list in your office file; (2) fix clear glitches in small safe steps, re-run the headless screenshot check before each push; (3) one cohesive theme across the Starship, Hub screen (hub2/index.html), Cockpit (markets/cockpit.html) and Jarvis pages: Captain's office is warm but menus are cold blue; make 3 theme previews (warm glass, Apple-crystal fog, dark gold) as images in memory/crew/designer-previews/ and ask Kylar to pick; do not switch the theme until he picks; (4) pending-questions book: a section 'Questions for Kylar' with picture options; (5) give each real agent in the roster an office/seat plan on the Starship (Ledger, Echo, Muse, Tinker, Penny) and a board view, as a design first; (6) each page gets its own Home Screen icon plan; (7) research multi-agent visualizations (towers/city/floating boxes) on GitHub and the web as alternatives. Never delete working features; never deploy a page that fails a headless load with zero page errors.

## Checklist (check each run; update the date when you actually researched it)
- Starship glitch audit: started 2026-12-19, last run 2026-12-21 (run 5, list below). Next: wall art for the four rooms, then click test at every zoom, swipe test end to end, bring Kalshi Office, Jarvis Lab, Design Studio and Tinker's Workshop up to the Captain's Office level
- Theme previews: made 2026-12-19 (run 3), images in memory/crew/designer-previews/ (warm-glass.png, apple-crystal-fog.png, dark-gold.png); waiting for Kylar's pick, theme NOT switched
- Multi-agent visualization research: never

## Board
### Done
- 2026-12-21 Muse run 5: wall art second pass for Kalshi Office (practice-money bar chart, LIVE OFF sign), Jarvis Lab (voice waveform, LISTENING sign), Design Studio (colour swatch frame, ONE CLEAN IDEA PER SCREEN sign) and Tinker's Workshop (pegboard, MEASURE TWICE sign). Decoration only, no click areas. Pictures: designer-previews/walls-design-studio.png, walls-kalshi-office.png.
- 2026-12-19 Muse: Sleeping Quarters removed completely (room, bunks, cat bed, map hull, goto menu, legend line, bunk panel). Later rooms shifted left 13.2 units; ship width 119.8; corridor now runs the full length to the last room (it used to stop before the Kalshi Office). During a Wi-Fi outage each agent now rests at their own desk with a zz bubble. SHIP centre, size and pan limits re-fitted.
### Looked into
### Proposed
### Waiting on Kylar
### Voted down / dropped (with reason)

## Memory shelf (facts this agent keeps, one per line, dated)

## After the trial
Run once a week unless Kylar says otherwise.


## STRICT STARSHIP RULES (Kylar, voice, 2026-12-19; follow exactly every run, nothing is "done" until the test log below says so)
1. REMOVE Sleeping Quarters completely (room, bunks, cat, agent sleep spots, map entries, goto menu). Agents that used it get a spot elsewhere. Keep the conference room WHERE IT IS (far end of the hallway, x=0). New rooms are only ever ADDED after the last room. The Captain already widened the drawing area (3500x1900), pan limits and added hull-following swipe; re-fit SHIP/SHIP_W/clamps to the real ship size after the removal.
2. TEST like Kylar: Playwright + /usr/bin/google-chrome (serve the repo folder together with support.js; page needs about 25 s to render). Phone viewports 390x780 and 430x930 with touch, plus desktop 1280x800. At EVERY zoom level from fully out to max in: screenshot, then look: nothing vanishes, nothing overlaps, text readable, rooms and boards render.
3. SWIPE test: a finger drag from the first room to the last room and back at several zoom levels must reach every room smoothly; no blank sky; no stuck camera. Pinch zoom and double-tap zoom work.
4. CLICK test: at each zoom level click EVERY agent, board, shelf, door, tray and status light; each opens the right panel and Back works. Report any dead or duplicate clickables.
5. Every room must be reachable by swipe and zoom and look as good as the original ones (Kalshi Office, Jarvis Lab, Design Studio, Tinker's Workshop). The three newest looked weak to Kylar: compare against the Captain's Office and bring them up (furniture, decoration, readable boards).
6. Write each run's test log in this file under TEST LOG (date, device sizes, zoom levels, what failed, what you fixed, screenshots described). Fix first, report after. Never push a page that renders blank: check the SVG has drawn shapes and run node --check on every script block.
7. Build a 'glitch beacon' (next big task): a tiny hidden control on the Starship page (long-press the clock) that sends the current camera position, zoom, open panel, last page errors and a small snapshot to the Pi so Kylar can report what he sees with one press; Claude reads it from memory/inbox. Browsers cannot stream his screen live; this is the closest, plus his iPhone screen recordings dropped in the chat.
8. Questions for Kylar go to memory/crew/waiting.md, never on your own board.

## TEST LOG
- 2026-12-19 Captain: whole ship visible at phone size (11 rooms), diagonal swipe reaches Tinker's Workshop and stops at the end; old limits had cut the ship off after the Kalshi Office. Sleeping Quarters still present.

## GLITCH LIST (numbered; F = fixed, O = open)
1. F Sleeping Quarters still in the ship (removed 2026-12-19).
2. F Hallway floor ended before the Kalshi Office, so the four newest rooms had no floor outside their doors (corridor now spans the ship).
3. F (first pass 2026-12-20) Kalshi Office, Jarvis Lab, Design Studio and Tinker's Workshop were sparse. Added to each: 3 plants, side table with lamp and mug, floor lamp with glow, door mat, plus one signature prop (Muse easel with paint swatches, Ledger candle-chart screen, Echo server rack, Tinker parts bench). Still lighter than the Captain's Office (no flag, rug layers, wall art); a second pass can add wall art.
4. O Page prints console errors for raw {{c.x}} / {{p.pts}} template text before it renders (harmless, no page errors; tidy later).
5. F (partly) Click test: every board, shelf, tray, agent and door hit in all 10 rooms opens its panel and Back closes it (phone and desktop, fly-to-room zoom). Still open: hits that are off-screen at that zoom need a pan-then-tap test, and the other zoom levels.
7. F Captain's Paper tray was covered by the Captain's click area (center tap opened the Captain). Fixed by ordering.
8. F The page had no viewport meta tag, so iPhones laid it out 980 px wide and shrank it: tiny clock and text, camera maths using the wrong width. Added the tag; clock and chip now readable.
9. O The Librarian's click area covers the Librarian shelf while she walks past it (animated, acceptable; leave unless Kylar complains).
10. F Clock was not clickable (pointer-events none); now long-press works for the glitch beacon.
6. F Theme previews made 2026-12-19 (mock screens with the same room card, menu, panel and chips in each theme). Kylar's pick still open (see waiting.md); do not switch before it.
11. F (first pass 2026-12-20, see item 3) VERIFIED 2026-12-19 by screenshot at phone 390x780: Design Studio has one desk, one board, two chairs and a bare floor next to the Captain's Office (flag, lamp, mission board, candle, rug, many props). Same gap as item 3; fill with furniture next run.
13. O VERIFIED 2026-12-21 by screenshot at phone 390x780: fly-to-room zoom has a floor of k=2.0, so on a phone the room is wider than the screen (Design Studio's DONE board is cut off at the right until you pan). Not changed; zoom floor looks deliberate (readable text). Decide later if Kylar wants a fit-width option.
14. F 2026-12-21 Side wall of the four newest offices was bare below the shelf; wall art added (item 3 second pass).
12. O NOT CONFIRMED whether it matters: the page asks fonts.googleapis.com, which the sandbox blocks (403); the page still renders with zero errors. Kylar's phone is not blocked, so no change.

## TEST LOG (continued)
- 2026-12-19 Muse: Chrome headless, phone 390x780 and 430x930 (touch) and desktop 1280x800. Whole ship fits at every size; all 10 rooms render (hulls: conference to Tinker's Workshop); flying to each room works; forced Wi-Fi outage then wake ran with zero page errors; node --check passed on all script blocks. Not yet done: per-zoom click test, finger-drag swipe test. Fixed: items 1 and 2 above.
- 2026-12-19 Muse run 2: phone 390x780 and desktop 1280x800. Click test per room at fly-to-room zoom: all 10 rooms, every hit opened its panel and Back closed it (desktop all 10 rooms clean; phone clean for everything on screen, 1 to 6 hits per room were off-screen at k=2 and need a pan test next). Swipe test (touch drag x40 along the ship at k=2): reached Tinker's Workshop from the Conference Room and came back; at fit zoom one drag moves to the last room; camera never stuck, no page errors. Zoom levels: fit and k=2 done, mid levels and max still to do. Fixed: items 7, 8, 10. Beacon built and tested with a fake receiver: long-press the clock about 0.8 s, it says REPORT SENT.

- 2026-12-20 Muse run 4: headless Chrome phone 390x780 (touch) and desktop 1280x800, flew to Kalshi, Jarvis, Design, Tinker and Captain rooms: 2897 SVG shapes drawn (was 2612), zero page errors, node --check passed on 3 script blocks. Screenshots compared: the four rooms now read as lived-in; Design Studio picture saved as designer-previews/studio-after-furniture.png. New function officeDecor() in index.html. Not done: per-zoom click test of the new props (they are decoration, no click areas, so no dead clickables added), mid/max zoom, pan-then-tap, multi-agent visualization research (still never), theme not switched.

## GLITCH BEACON (built 2026-12-19)
Long-press the clock on the Starship page for about 0.8 s. The page posts camera, zoom, open panel, visible rooms, last 8 page errors and shape count to the Pi (port 8099, /beacon, handler added to voice/phone_voice.py, last 20 kept in voice-data/starship-beacon.json). tasks/status_report.sh copies the newest 8 into memory/inbox/starship-beacon.md, so Claude reads it from the repo. The clock shows REPORT SENT, NO PI LINK or SEND FAILED. It needs the Pi to pull this commit and phone-voice to restart (Echo/Captain: restart service phone-voice once). Not yet included: a picture; browsers cannot capture the screen, so Kylar should also drop an iPhone screen recording in the chat.

- 2026-12-19 Muse run 3 (14:48 Central): no change to index.html this run. Headless Chrome at phone 390x780 (touch) and desktop 1280x800: 2612 SVG shapes drawn, zero page errors, flew to Captain, Kalshi, Jarvis, Design and Tinker rooms with zero errors, node --check passed on all 4 script blocks. Screenshots compared Captain's Office to Design Studio: confirmed glitch 3/11 (sparse rooms). Made the 3 theme previews. Not done: mid/max zoom click tests, pan-then-tap, furniture for the four sparse rooms.

- 2026-12-21 Muse run 5: headless Chrome (google-chrome, Playwright) phone 390x780 and 430x930 (touch) and desktop 1280x800. Before: 2917 SVG shapes, after: 2955, zero page errors at all three sizes, node --check ok on both script blocks. Flew to Captain, Conference, Kalshi, Jarvis, Design and Tinker rooms; compared before/after screenshots: new frames sit on the side wall, readable at desktop, no overlap with shelf, desk or plants. No new clickables added. Not done: mid/max zoom click test, pan-then-tap, multi-agent visualization research (still never), theme not switched.

## Questions for Kylar
One open: pick a theme (warm glass, Apple-crystal fog, dark gold). Pictures in designer-previews/. The question itself lives in waiting.md (OPEN); nothing changes until he answers.
