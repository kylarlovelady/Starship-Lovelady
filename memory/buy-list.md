# Buy list (all projects). THIS FILE IS THE BUY-LIST WALL IN TINKER'S OFFICE (one place; Tinker keeps it current, Kylar can add or strike anything)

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

### SHOPPING LIST
Master bedroom unit:
| Item | Price | Status |
|---|---|---|
| reSpeaker XVF3800 USB plain (Seeed SKU 101991441) | $61.99, in stock | VERIFIED 12-19 (Seeed, computingforgeeks 12-12) |
| Raspberry Pi 5 2 GB | $77.50 list | VERIFIED 12-19 (Raspberry Pi price rise 10-01-2026; 4 GB is $110 if wanted for headroom) |
| Official Raspberry Pi 27 W USB-C power supply (black, US plug) | $17.25 | VERIFIED 12-19 (SparkFun) |
| microSD | $0: Kylar already has SD cards for all his Pis and reflashes one for the Pi 5 | OWNED |
| Pebble speaker | own | USB power from the Pi, no hub needed (Pi 5 has 4 USB ports); no OTG cable, no hub |
Subtotal about $157 (61.99 + 77.50 + 17.25).

Living room: second XVF3800 $61.99 (VERIFIED). Subtotal $62.

TOTAL about $219 for two rooms (Pi 5 2 GB, two mics). LATER: Touch Display 2 7 in $60 list, retailers $88 to $154 so shop around (VERIFIED range 12-19), plus a case/stand about $45 EST.

### Open items Tinker must close on its next run (EST lines above)
Verify an exact 27 W supply and SD card with live prices; check Seeed shipping date to Texas and whether an Amazon/Micro Center option can be picked up Saturday; check the XVF3800 + Pi 5 + Pebble echo-cancel question on GitHub issues; check linux-voice-assistant XVF3800 support; give Echo the satellite software change plan.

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
