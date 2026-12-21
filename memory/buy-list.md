# Buy list (all projects). THIS FILE IS THE BUY-LIST WALL IN TINKER'S OFFICE (one place; Tinker keeps it current, Kylar can add or strike anything)

## RUN NOTE (Tinker, 2026-12-21 4:30 pm Central): LIVE RE-CHECK BLOCKED A THIRD TIME, CART BELOW UNCHANGED
Today is Sunday Dec 21; the Saturday Dec 20 date has passed, and nothing in the repo says Kylar bought the cart (NOT CONFIRMED either way; Kylar, tell Tinker if you ordered). Tried to read the Seeed XVF3800 page and the SparkFun Pi 5 2GB and 27W supply pages: all refused (permission request unanswered, error says do not retry), so no price, stock or shipping was re-verified. One web search returned titles only, no prices. Nothing guessed, nothing changed in the cart numbers (last verified 2026-12-19: $197.05 for 2 mics + Pi 5 2GB + 27W supply, plus about $12 EST cables).
Deadline to remember: Seeed's holiday banner mentioned order cutoffs around Dec 27 and Dec 29 to 31 (seen 12-19, NOT re-read). If the mics are not ordered yet, order soon.
New lead, NOT READ yet (title and link only, one source so far): HA community thread comparing Voice PE, FutureProofHomes Satellite1 and the Seeed XVF3800: https://community.home-assistant.io/t/voice-satellite-comparison-ha-voice-pe-vs-futureproofhomes-satellite1-vs-seeed-respeaker-xvf3800/1026509 . Also the XVF3800 ESPHome thread https://community.home-assistant.io/t/respeaker-xmos-xvf3800-esphome-integration/927241 and https://github.com/formatBCE/Respeaker-XVF3800-ESPHome-integration (ESP32 route, not our plain-USB plan). Next run: read them for owner reports on Pi plus USB plus speaker echo cancel.

## RUN NOTE (Tinker, 2026-12-20 4:30 pm Central): LIVE RE-CHECK BLOCKED AGAIN, SATURDAY CART BELOW USES LAST VERIFIED NUMBERS
Tried to read Seeed (store and wiki), SparkFun (Pi 5 2GB, 27W supply), CanaKit and Creative (Pebble V3) live. Every fetch was refused (permission request unanswered, nothing returned). Two web searches returned only page titles and links, no price, stock or spec text. So NO number was re-verified today; nothing below is new. Not guessed, not changed.
SATURDAY CART (as of last verified reads, 2026-12-19; confirm totals at checkout):
| Where | Item | Qty | Price | Status |
|---|---|---|---|---|
| Seeed (seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html) | reSpeaker XVF3800 USB 4-Mic Array, plain, SKU 101991441 | 2 now (master bedroom + living room); 4 if the test is skipped | $54.90 each = $109.80 for 2 | PRICE VERIFIED 12-19 (Kylar's screenshot and page text). "100+ in stock", ships from CN warehouse. Arrival date NOT CONFIRMED. Holiday banner mentions Dec 27 and Dec 29 to 31 order cutoffs, so order today. |
| SparkFun (sparkfun.com/raspberry-pi-5-2gb.html) | Raspberry Pi 5 2GB, master bedroom | 1 | $70.00 | Last read 12-19 by the Captain, in stock. NOT re-read. Backup CanaKit $77.50 (VERIFIED 12-19). |
| SparkFun | Raspberry Pi 27W USB-C supply, black | 1 | $17.25 | Last read 12-19. NOT re-read. |
| Local store | 3.5 mm male-to-male aux cable (array jack to Pebble aux-in), short | 1 | about $6 EST | Not in inventory. Price EST. |
| Local store | USB-A to USB-C cable for the array (Seeed box has only the array) | 1 | about $6 EST | EST. Skip if a spare is on hand. |
TOTAL for the master bedroom unit plus the living room mic: $109.80 + $70.00 + $17.25 = $197.05 VERIFIED-as-of 12-19, plus about $12 EST cables = about $209 before tax and shipping.
Kitchen: mic is NOT on this list because the kitchen is a screen with its own Pi 5 4GB and no satellite job yet; add a third array only if Kylar wants one there.
Small powered USB hub: NOT needed for the master bedroom, because it gets a Pi 5 (4 USB ports; decision 12-19, Pi Zero 2 W has one port). If the Zero 2 W is used instead, add a Pi Zero micro-B to USB-A OTG adapter $3.95 (SparkFun) and a powered hub (price NOT CONFIRMED, not researched).
Compatibility, plainly: (1) XVF3800 plain model with USB audio on a Raspberry Pi: community fork of linux-voice-assistant supports it (commit 2026-01-12). Upstream README does not mention it. (2) Pi Zero 2 W with the array: NOT CONFIRMED, only a warning for a different ReSpeaker board. (3) Pebble on the array's 3.5 mm jack: the jack is an output (Seeed wiki); echo cancel through it is NOT CONFIRMED; Pebble V3 has aux-in per Creative page (stored copy), Kylar says his has none, conflict NOT CONFIRMED. Fallback is free: Pebble on the Pi's own USB audio.
Still needed to close these: someone with page access to read the live Seeed price, stock and shipping, and the Creative Pebble page.

## RUN NOTE (Tinker, 2026-12-19 4:23 pm Central): LIVE RE-CHECK BLOCKED, NOTHING CHANGED
Every page read this run (Seeed XVF3800, SparkFun Pi 5 2GB, SparkFun 27W supply, SparkFun OTG adapter, CanaKit Pi 5 2GB) was refused by the fetch tool (permission request unanswered, no page returned). A web search returned only wiki and article links with no price, stock or Zero 2 W/AEC facts. So NO price in this file was re-verified today after the earlier reads: the v5 and FINAL ORDER SHEET numbers below stand as last read (mic $54.90 VERIFIED on Seeed 2026-12-19 earlier; SparkFun Pi $70.00 and supply $17.25 as the Captain read them, NOT re-read by Tinker). Still NOT CONFIRMED: stock and shipping time for the Seeed mic, SparkFun stock/price at checkout, Saturday local pickup, echo cancel over the array's 3.5 mm jack. Confirm the cart total at checkout. Nothing was bought.

## SATURDAY DEC 20, 2026 BUY LIST v3 (Captain, 2026-12-19 13:10: decisions made, not options)
Format rule (Kylar): ALREADY HAVE first; then DECISION per room with a confidence number, what fails the other X percent, and the exact upgrade; then prices marked VERIFIED (read on a live page, with date) or EST. Kylar never has to verify anything.

### ALREADY HAVE (do not buy)
- Living room hub: Pi 5 8 GB "LoveladyMainAiHub", Pironman 5 case, Hailo-8, USB SSD; MXL AC-44 boundary mic (weak).
- Kitchen screen: GeekPi 10.1 in touch screen + its own Pi 5 4 GB + 27 W supply + cables.
- SD cards for all his Pis (reflash for new Pi 5s).
- Bedroom parts: 3 x Pi Zero 2 W (clear cases, not set up), 3 x Pebble USB speakers, 3 dongle mics (poor, shelved).
- Desktop PC (RTX 2060), Bambu printer, Steam Deck LCD, Note 20 Ultra, Hue lights.

### DECISION 1: are the Pi Zero 2 W satellites good enough? (Captain's estimate from GitHub and creator/community reports)
- Zero 2 W as a plain voice satellite in a quiet room (mic + speaker, no screen): about 80 to 85% it works fine. It is the reference hardware for the new satellite software (linux-voice-assistant). Risks, the other 15 to 20%: 2.4 GHz Wi-Fi only (drops in noisy homes), one USB port, 512 MB RAM, reports of USB drop-outs on a Zero with a ReSpeaker board.
- Zero 2 W for the MASTER BEDROOM: NOT good enough, because that room is the alarm room (4 am Sharee, Kylar's alarms, owner-only stop, 1-hour ringing) and is planned to get a screen (dark clock, doorbell live view). A Zero cannot drive the official Pi touch display and is too small for video. DECISION: master bedroom gets a Pi 5 2 GB.
- Warren and twins rooms: keep the Zero for now (voice only). If one drops Wi-Fi or USB in the first week (the 15 to 20%), swap it for a Pi 5 2 GB at the same cost as below. Do NOT buy extra Pi 5s until a Zero fails.
- Living room: hub Pi 5 is already plenty; it only needs the better mic.

### DECISION 2: mic = reSpeaker XVF3800 USB, plain (no ESP32, no case). Best-rated Pi satellite mic in 2026 guides, 4 mics, echo cancel, 5 m. Confidence about 90%. The 10%: the Pebble plugged into the array's jack may not be the echo reference; fallback = plug the Pebble into the Pi's USB audio and test; both are free to try.

### DECISION 3: optional screen = Raspberry Pi Touch Display 2, 7 in (DSI ribbon, powered from the Pi, works on Pi 5, used by people as alarm clocks with backlight turned down at night). Honest limit: it is LCD, not OLED, so "dark clock" is dim, not truly black. Buy later, after the bedroom unit works. 5 in ($40) is too small. Kitchen keeps the GeekPi 10.1.

### SHOPPING LIST v5 (Tinker, 2026-12-19, supersedes v4 prices; nothing bought)
ALREADY HAVE (do not buy): living room hub Pi 5 8 GB + Hailo + Pironman, kitchen Pi 5 4 GB kit with its own supply, SD cards for every Pi, 3 Pi Zero 2 W, 3 Pebble speakers, MXL mic, 3 dongle mics. So the living room and kitchen need a MIC ONLY, no Pi.
| Item | Qty | Price | Status | Link |
|---|---|---|---|---|
| reSpeaker XVF3800 USB 4-Mic Array, plain (SKU 101991441, no XIAO, no case; ships with USB audio firmware) | 2 (master bedroom, living room) | $54.90 each = $109.80 | PRICE VERIFIED 2026-12-19 (Seeed page text and price tag "USD$54.90"). Stock NOT CONFIRMED (page has no stock text). Shipping time NOT CONFIRMED ("calculated at checkout"). | https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html |
| Raspberry Pi 5 2GB board, master bedroom (SparkFun, cheaper) | 1 | $70.00 | Captain read $70.00 In stock (search result) 2026-12-19; Tinker could NOT re-read (fetch refused). Backup: CanaKit $77.50, VERIFIED earlier today, not re-read this run. | https://www.sparkfun.com/raspberry-pi-5-2gb.html |
| Raspberry Pi 27W USB-C supply, black (SparkFun) | 1 | $17.25 | NOT re-read this run (fetch refused). Last read $17.25 on 2026-12-19. | https://www.sparkfun.com/raspberry-pi-27w-usb-c-pd-power-supply-black.html |
TOTAL: $109.80 + $70.00 + $17.25 = $197.05 before tax and shipping (with the CanaKit Pi instead: $204.55). Replaces v4's $219 and the Captain sheet's $211.23; the drop is the mic, $61.99 down to $54.90. Mic price is the only number Tinker re-read this run; buy Pi and supply at one store (SparkFun) so shipping is paid once.
Cable: Pebble V3 has a 3.5 mm aux-in; a short 3.5 mm male-to-male cable is needed to run it from the array jack. Not in the inventory, so ~$6 EST (add one; not verified).
Why each: mic = echo-cancelling far-field hearing so "stop" works over a ringing alarm; Pi 5 2GB = the master bedroom is the alarm room and is planned to get a screen, a Zero 2 W cannot carry that; supply = Pi 5 needs 5 A.
Cables: none to buy. The mic and Pebble plug into Pi 5 USB ports; no hub is needed on a Pi 5. The earlier "small powered USB hub" idea is only needed if a room stays on a Zero 2 W (one USB port).

NOT CONFIRMED (checked 2026-12-19, could not settle):
1. Echo cancel path (researched again 2026-12-19). Seeed wiki: NOT STATED. XMOS XVF3800 user guide v3.2.1 (setting up the hardware): the loudspeaker is connected to the chip board's own LINE OUT, the host plays the far-end audio to the chip, and "By default the system uses the left channel (channel 0 on I2S) as the AEC reference signal"; "The AEC requires a reference signal be present in order to converge". NOT STATED in words: that USB playback is the reference, or that a speaker on another sound card would fail. XMOS datasheet and theory-of-operation pages returned empty for the fetcher. My reading, labeled NOT CONFIRMED: the chip only echo-cancels audio it is itself sent, so the speaker should be driven from the array (audio played to the array as the USB sound card, out its 3.5 mm jack). A Pebble on the Pi's own USB audio would bypass the chip and probably get no echo cancel (about 75% sure). So the plan changes: PRIMARY = Pebble fed by aux cable from the array jack; the Pi-USB-audio way is only a fallback test. No GitHub issue was found that settles it.
2. Pebble: CONFLICT, NOT CONFIRMED. Creative's V3 page (stored copy, undated): "single USB-C connection for both audio and power", USB-C to USB-A converter included, 3.5 mm AUX-in (cable not included), USB audio yes, Bluetooth 5.0 (VERIFIED). Creative's family page lists no Pebble that is USB-A powered with no aux (original Pebble and Pebble Plus are USB-A but have AUX-in). Kylar's Amazon order screenshot says V3 (repo, 2026-12-19). Kylar says his are USB-A with no aux; the converter explains "USB-A", and his photo shows a round hole beside the cable that looks like the aux jack. Most likely V3 with aux (about 85%); a 3.5 mm male-to-male cable decides it. Cheap check: plug a headphone plug into the round hole.
REPLACEMENT if a Pebble truly has no aux: Creative Pebble V2, USB-C power plus aux-in, $38.99 (read earlier 2026-12-19, not re-read), about 80% confident it fits (aux from the array jack, power from a Pi USB port); the other 20%: low volume from Pi USB power on the H gain setting, fix with the 5 V 2 A supply. Alternative: a 5 W speaker on the board's JST speaker port (Seeed wiki: "supports 5W amplified speakers"); price NOT CONFIRMED.
3. Stock and shipping for the Seeed mic, and Micro Center Saturday pickup: not confirmed.
4. SparkFun and CanaKit prices and the 27W supply were not re-read this run.
Plan: Pebble on the array's jack by aux cable first; test the Pi-USB-audio way only as a comparison.

(older) ### SHOPPING LIST (v4, Tinker 2026-12-19 evening; replaces v3 prices)
Master bedroom unit:
| Item | Price | Status | Link |
|---|---|---|---|
| reSpeaker XVF3800 USB 4-Mic Array, plain (no ESP32, no case), Seeed | $61.99 | CARRIED from the 12-19 midday check (Seeed, in stock). Tinker could not open the Seeed page tonight (fetch blocked), so NOT re-read. Confirm at checkout. | https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html |
| Raspberry Pi 5 2GB board only (CanaKit SKU PI5-2GB) | $77.50 | VERIFIED 12-19 (live CanaKit page, In Stock) | https://www.canakit.com/raspberry-pi-5-2gb.html |
| Raspberry Pi 27W USB-C PD power supply, black (SparkFun) | $17.25 | Captain read $17.25 at SparkFun 12-19; Tinker re-read only a stored copy dated 2026-10-27 (same price), so confirm at checkout. Cheaper option Kylar already chose for the kitchen: SANOOV 27W 5.1V 5A GaN, $10.99 (his own cart price, Nov 8, not re-checked). | https://www.sparkfun.com/raspberry-pi-27w-usb-c-pd-power-supply-black.html |
| microSD | $0: Kylar already owns SD cards for all his Pis; reflash one | OWNED | none |
| Pebble speaker | own | USB power from the Pi (no hub needed) | |
Subtotal about $157 (61.99 + 77.50 + 17.25).

Living room: second XVF3800 $61.99 (same status as above). Subtotal $62.

TOTAL about $219 before tax and shipping for two rooms (Pi 5 2 GB, two mics, one supply). Only the Pi 5 price is a live read tonight; the mics are carried from midday and the supply is as marked.

Saturday pickup: Micro Center Pi 5 2GB page would not load for Tinker, so local pickup stock is NOT confirmed. Seeed shipping time to Texas is NOT confirmed. If the mic cannot arrive by Saturday, buy the Pi side first and test with the dongle mic until it ships.

SCREEN PICK (master bedroom, buy after the unit works): Raspberry Pi Touch Display 2, 7 in. Prices read live 12-19: SparkFun $84.95 (in stock per page summary; price VERIFIED) https://www.sparkfun.com/raspberry-pi-touch-display-2.html ; CanaKit $87.95 (stock not shown) ; Adafruit $154.20 (VERIFIED 79 in stock, too dear). Pick SparkFun, about 90% confident it is the right screen (the 10 in is out of stock at Adafruit and too big for a nightstand). The other 10%: it is LCD, so the "dark clock" is dim, not black; fallback is a dimmed dark-theme page. Case/stand about $45 EST (or Kylar prints one on the Bambu: print it, $0).
CABLES: the mic plugs straight into a Pi 5 USB port and the Pebble into another, so the unit needs no hub and no adapters. The screen's ribbon cable: not confirmed whether the box includes the Pi 5 version (EST, check the box on arrival; a 22-to-15 pin adapter cable is about $5 if missing).

SATURDAY PICKUP: Micro Center's Austin store page loaded only as a stored copy, and the Pi 5 2GB product page failed again, so same-day pickup stock is NOT confirmed. Seeed shipping time to Texas: Seeed's support page redirected and could not be read, so NOT confirmed. Adafruit shows a holiday shipping deadline of 12/21 for USPS, so anything ordered online now probably misses Christmas week unless it ships Monday: buy the Pi 5 and supply first.

### CAPTAIN ORDER SHEET (2026-12-19 14:50, Kylar asked what to buy and where)
- Pi 5 2GB board: SparkFun $70.00, In stock (search result read 12-19; CanaKit $77.50 In Stock is the backup). https://www.sparkfun.com/raspberry-pi-5-2gb.html
- Official 27W supply, black: SparkFun $17.25, In stock (same order as the Pi).
- reSpeaker XVF3800 USB plain x2: Seeed Studio store, $61.99 each CARRIED from the 12-19 midday read, not re-read at this time. https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html
- Total about $211.23 before tax and shipping (70.00 + 17.25 + 2 x 61.99). Two stores: SparkFun (Pi + supply), Seeed (2 mics).
- Amazon: NOT CONFIRMED. Searches found no Amazon listing for the XVF3800 or the Pi 5 2GB. Not needed: the stores above sell everything.
- Shipping time and Saturday/Sunday pickup: NOT CONFIRMED for SparkFun or Seeed. Micro Center showed 10 Pi 5 2GB in stock at its Sharonville store (Ohio), not Kylar's.

### KYLAR'S ORDER DECISION (2026-12-19 14:55)
- Kylar wants 4 XVF3800 mics now (master bedroom, living room, Warren, twins); his Amazon cart had 4 x $79.90 = $319.60 (Seeed with-case listing, Prime, delivery Jan 4 to 14). Tinker's Seeed price is $54.90 each = $219.60 for 4 (stock and shipping NOT CONFIRMED). Captain told him the $100 gap.
- Also needed: Pi 5 2GB $70.00 + 27 W supply $17.25 at SparkFun (master bedroom); 4 short 3.5 mm male-to-male aux cables (~$6 each EST, not verified, none in inventory); 2 micro-USB OTG adapters for the two Pi Zero 2 W rooms (~$6 each EST, none in inventory). Zero 2 W has ONE micro-USB data port (VERIFIED, Raspberry Pi/Jeff Geerling). Whether a Zero can power the mic directly is NOT CONFIRMED; Tinker to say if a powered hub is needed.

### FINAL ORDER SHEET (Captain, 2026-12-19 15:10, Kylar: "fuck Amazon, prices too high"; supersedes every earlier total)
Order 1, Seeed Studio store (seeedstudio.com): 4 x reSpeaker XVF3800 USB 4-Mic Array, plain, SKU 101991441, USD $54.90 each = $219.60. PRICE VERIFIED 12-19 on the live page. Stock and shipping time NOT CONFIRMED (page has neither). Box lists ONLY the array: no USB cable.
Order 2, SparkFun (sparkfun.com): Pi 5 2GB $70.00 (in stock, read 12-19) + official 27 W supply $17.25 (in stock) + 2 x Pi Zero micro-B to USB-A socket OTG adapter $3.95 = $7.90 (in stock; SparkFun notes it is suggested for the Zero W, Zero 2 W uses the same port). Subtotal $95.15.
Local store, same day: 4 x 3.5 mm male-to-male aux cable and 4 x USB-A to USB-C cable (one per mic). EST $4 to $8 each. Not in inventory. Skip any Kylar already has spare.
Totals before tax and shipping: $219.60 + $95.15 = $314.75 VERIFIED prices; cables about $40 to $60 EST on top.
Amazon compared 12-19: mic $79.90 with case (Jan 4 to 14), Pi 5 2GB board $119.99 "High price", official 27 W supply unavailable. Do not buy there.

- 2026-12-19 15:20 Kylar's Seeed screen recording (In-stock filter ON): plain XVF3800 SKU 101991441 $54.90 is listed under In stock but shows NO warehouse flag; the case version SKU 114993701 ($59.90) shows a US warehouse flag; XIAO ESP32 versions 114993700 $60.90 and 114993702 $64.90 also US. Shipping times NOT CONFIRMED. Captain pick: case version 114993701, 4 x $59.90 = $239.60 (US warehouse should ship faster, about 70% confident), fallback the plain one at $219.60.

- 2026-12-19 15:30 CORRECTION from Kylar's 2nd Seeed recording: case version SKU 114993701 product page shows $63.99 (10+ $58.99), 'On backorder', 'Estimated Warehouse Arrival: Jan 13, 2027', ships from US warehouse, button 'Back Order'. The list card said $59.90 and 'Warehouse Available' but the page says backorder. The 15:20 Captain pick of the case version is WITHDRAWN. Plain version 101991441 ($54.90, in the In-stock filter list, no warehouse flag): arrival date NOT CONFIRMED, asked Kylar to record its page (the arrival bar is not in the page text the Captain can read).

- 2026-12-19 15:45 CAPTAIN RESEARCH DECISION (Kylar: stop sending screenshots, research it): BUY 4 x plain XVF3800 SKU 101991441, $54.90 each = $219.60, Seeed store. Evidence: Dec 2026 guides call it the best Pi satellite mic (computingforgeeks, Seeed store in stock, Amazon unavailable); an HA community comparison of Voice PE vs Satellite1 vs XVF3800 says the best results were the reSpeaker as USB on a wired Pi; Seeed's page says the no-XIAO versions 101991441 and 114993701 ship with USB audio firmware (the XIAO versions ship with I2S firmware and are NOT seen as USB). Only other US seller found: Newegg $118.99. Case version 114993701 is backordered to Jan 13, 2027, so skip it. Plain version arrival date NOT CONFIRMED (no US warehouse flag in Kylar's list view); do not count on Christmas.
- ECHO CANCEL RISK (NOT CONFIRMED): HA forum comparison says with an EXTERNAL speaker the XVF3800 gets no echo reference; another user says audio sent THROUGH the array's 3.5 mm jack should have the reference, and Seeed devs say AEC works best with the speaker under the array. Echo: send ALL playback (alarm included) through the array's USB audio output and 3.5 mm jack to the Pebble aux-in, test 'stop' over a ringing alarm; keep the physical stop button as the safety net.

- 2026-12-19 15:25 VERIFIED from Kylar's screenshot of the Seeed page for plain SKU 101991441: $54.90 (10+ at $49.90), '100+ in stock', 'Ships from CN Warehouse', 1 review (4 stars). Arrival date NOT CONFIRMED (checkout shows shipping). A holiday banner at the top was cut off (mentions Dec 27 orders and Dec 29 to 31 orders on Jan 1). ORDER: 4 x $54.90 now, pick the fastest shipping at checkout.

### ANSWER: will the 3 Zero 2 W hold up in Warren's and the twins' rooms?
About 75% yes for voice-only (quiet rooms, XVF3800 plus Pebble, wake word and speech run on the hub). Evidence: upstream linux-voice-assistant README names the Zero 2 W as a recommended satellite and its minimum is 512 MB / 1 GHz; one user reportedly runs it on Zero 2 boards with PipeWire. Against: a July 2025 forum thread says avoid it (pre-LVA), the README flags a ReSpeaker Lite problem on the Zero 2 W, only one USB port (needs a hub for mic plus speaker unless the Pebble uses the array jack), 2.4 GHz Wi-Fi only. The other 25%: dropouts or stutter. Exact upgrade if one fails: Pi 5 2GB $77.50 (VERIFIED, CanaKit) plus 27W supply $17.25 = $94.75 per room, SD card owned. Rule: test ONE Zero first with the Pebble in the array's jack; if it stutters in the first week, swap that room only.

### Compatibility findings (Tinker, 2026-12-19)
- XVF3800 over USB works with linux-voice-assistant in a community fork (commit 2026-01-12 "Add ReSpeaker XVF3800 USB 4-Mic Array support"). The upstream OHF-Voice README does not mention the XVF3800; Echo should confirm which version the Pi will run.
- The 3.5 mm jack on the array is an audio OUTPUT (headphones or active speakers per Seeed wiki). Whether the chip's echo cancel covers audio played through that jack is NOT stated on the wiki: keep the fallback (Pebble on the Pi's own USB audio, test both).
- Pi Zero 2 W: upstream README lists it as a recommended satellite (with the Satellite1 Hat) and the minimum is 1 GHz / 512 MB, but it notes the ReSpeaker Lite has a problem on the Zero 2 W, and a July 2025 HA forum thread (Wyoming era, before LVA) says not to use it. One user reportedly runs LVA on Zero 2 boards with PipeWire (unverified). Keep the v3 decision: Pi 5 in the master bedroom, Zero in the kids' rooms with a Pi 5 swap if it stutters.
- LVA upstream calls itself experimental; Docker is the recommended install.

### Still open for Tinker's next run
Re-read the Seeed page for price/stock/shipping; live SD card price; Micro Center and Amazon Saturday availability; confirm 27W price live; give Echo the satellite software change plan.

## To buy
| Project | Item | Why | Added |
|---|---|---|---|
| Jarvis at home | Better room mic: ReSpeaker XVF3800 or Home Assistant Voice Preview Edition | Far-field mic with echo cancel and noise suppression so Jarvis hears Sharee and Kylar reliably | 2026-11-05 |
| Truck (F-250) | SIM/router for the truck | Connectivity for the truck project | 2026-11-05 |
| Truck (Expedition) | Sensor bracket / brush guard | Expedition fix | 2026-11-05 |
| Truck (Expedition) | Rear bumper guard | Expedition fix | 2026-11-05 |
| Truck (F-250) | Dyno tune | Powerstroke tune | 2026-11-05 |
| Living room build | Wall touch-screen Pi panel with good speakers (keys-holder spot) | Family control panel: screensaver, cameras, Home Assistant lights | 2026-11-07 |
| Living room build | Digital calendar for the wall above the tower | Calendar spot | 2026-11-07 |
| Living room build | PoE switch, in-wall rated Cat6, PoE splitters or PoE-powered panels | One cable per spot instead of power plus network | 2026-11-07 |
| Living room build | Wall-fishing kit: fish tape or glow rods, stud finder, old-work low-voltage brackets, keystone wall plates, drywall saw | Run the cables inside the walls | 2026-11-07 |
| Living room build | Case (aluminum look, window, lights), 1000 W+ PSU, motherboard, CPU, 64 GB RAM (RAM is very expensive right now), NVMe, graphics card (24 to 32 GB) | New compact AI computer for the TV-stand cubby. NOT decided: needs cubby measurements and budget first | 2026-11-07 |
| Kitchen screen (living room build) | Pi 5 4GB kit (SANOOV, active cooler and vented case; Amazon listing Kylar found 11-08) | Brain behind the GeekPi 10.1 touch screen | 2026-11-08 |
| Kitchen screen (living room build) | 27W USB-C power supply (5V/5A). IN CART 2026-11-08: SANOOV 27W 5.1V 5A GaN PD, $10.99, arrives Nov 10 (replaced the official one) | Pi 5 needs 5A; one cord out of the frame | 2026-11-08 |
| Kitchen screen (living room build) | microSD 32GB+ (A2) | Pi OS | 2026-11-08 |
| Kitchen screen (living room build) | Micro-HDMI to HDMI cable about 6 in; USB-A to USB-C cable about 6 in (touch) | Short internal cables, hidden in the 3D-printed ASA shell | 2026-11-08 |
| Kitchen screen (living room build) | M2.5 black screw kit (Kernmax 1120 pc) | In CART 2026-11-08: screen tabs, 20 faceplate screws, 4 x M2.5 x 20 to join case halves. M3 x 30 hinge pins are Kylar's own. | 2026-11-08 |
| Kitchen screen (living room build) | 90 degree HDMI adapter (male to female, low profile, cable exits toward the back of the screen) | Alvin's HDMI end is a straight plug that sticks out about 25 mm; adapter keeps the cable inside the cable bay | 2026-11-08 |
| Pi hardening | Battery backup (UPS) for the Pi, separate small power supply, Ethernet run | Pi always on, independent of the big PC | 2026-11-07 |

## Bought
(none yet)
| Kitchen screen (living room build) | MAYBE: short (about 1 ft) flexible right-angle HDMI male-to-female extension | v6 check: 90 degree adapter + straight full-size plug needs about 50 mm past the port, the case bay gives 36 to 37 mm. Decide at the Nov 10 dry fit (Prime 2-day) | 2026-11-08 |

## Hardware to look at (2026-12-19, Kylar)
Camera for the living room (night capable, NoIR + IR) feeding the Hailo; small LCD or the Pironman OLED for the face; speakers/mics for satellites; storage (SSDs for local camera recording); possible new desktop; Hardware Engineer agent to price the best-of-the-best first, then cheaper. Bought already: small Pis for bedroom satellites (not set up yet).

| Master bedroom satellite | ReSpeaker XVF3800 USB 4-mic array (about $55-70) + small powered USB hub (hub also powers the Pebble speaker) | Echo-cancelled mic so 'stop' works over a ringing alarm; test in master bedroom first, same build for all 3 bedrooms | 2026-12-19 |
