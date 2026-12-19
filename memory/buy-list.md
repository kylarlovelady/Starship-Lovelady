# Buy list (all projects)

## SATURDAY DEC 20, 2026 BUY LIST v2 (Captain + Tinker, rebuilt 2026-12-19 12:55 after Kylar caught two mistakes; nothing bought)
Rule: list what he HAS first, price only what is missing, mark each price VERIFIED (read on a live page today) or EST.

### ALREADY HAVE (do not buy)
- Living room hub: Pi 5 8 GB "LoveladyMainAiHub" in Pironman 5 case, Hailo-8, USB SSD, running Home Assistant, Jarvis, Pi-hole, wyoming satellite (hub-satellite service) with an MXL AC-44 boundary mic.
- Kitchen screen: GeekPi 10.1 in touch screen with its OWN Pi 5 4 GB (LoveladyMainAiHubSCREEN), SD card, 27 W supply, cables in the cart/bought 11-08.
- Bedroom satellites: 3 x Pi Zero 2 W in clear cases (ordered Oct 16, not set up), 3 x Pebble USB speakers, 3 tiny USB dongle mics (poor, shelved).
- Also: desktop PC (RTX 2060), Bambu printer, Steam Deck LCD, Galaxy Note 20 Ultra, Hue lights.

### Master bedroom (one test unit; same build later for Warren and twins)
| Item | Price | Status |
|---|---|---|
| reSpeaker XMOS XVF3800 USB 4-Mic Array, PLAIN USB (Seeed SKU 101991441, no XIAO ESP32S3, no case) | $61.99 single, "In stock" on Seeed page (10+ price $55.99) | VERIFIED today. Case version (SKU 114993701) is $58.99-$59.90 at OpenELAB/Mouser but ships from China or 28-day lead: skip |
| Micro-USB to USB-A OTG adapter (StarTech UUSBOTG or Pi Hut/Raspberry Pi OTG) | $4.29 to $8.16 | VERIFIED range (Walmart listings) |
| Powered USB hub, 4 port, own wall adapter | about $15 | EST, no product checked yet |
| USB-A to USB-C cable (hub to the mic array) | about $6 | EST |
| Speaker | own Pebble | nothing to buy |
Subtotal about $91 (two EST lines).

### Living room (hub Pi already there: ONLY the mic)
| reSpeaker XVF3800 plain USB, plugs into the hub Pi 5, replaces the MXL boundary mic | $61.99 | VERIFIED today |
Subtotal about $62.

TOTAL about $153. Cheaper plan: buy ONE mic + hub + cables (about $91), test in the bedroom, then the second mic.

### What research found (2026-12-19)
- Seeed lists the plain USB board at $61.99 single, "In stock"; shipping/dispatch dates NOT confirmed, so Saturday pickup is unlikely (online order).
- Home Assistant Voice Preview Edition ($59 MSRP) is mostly sold out; only a Newegg China seller at $137.68. Not recommended.
- Wyoming-satellite (the current satellite software) is now marked DEPRECATED; its replacement is linux-voice-assistant (OHF-Voice, ESPHome protocol, aimed at Pi Zero 2 W class hardware). Echo must plan the move.
- Community reports: Pi Zero 2 W works but has only 2.4 GHz Wi-Fi (noisy homes drop it) and a ReSpeaker Lite lost USB on a Zero. Kylar's Wi-Fi is "very strong", so test one Zero first. Best results reported: XVF3800 over USB on a wired Pi; fallback if the Zero struggles = Pi 5 or a cheap ESP32-S3 satellite.
- Still unconfirmed: echo cancelling when the Pebble plugs into the XVF3800 jack; hub model; Pebble model.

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
