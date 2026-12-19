# Buy list (all projects)

## SATURDAY DEC 20, 2026 BUY LIST (Tinker, prepared 2026-12-19; nothing bought)
Goal: build and test ONE master-bedroom satellite, plus a mic and Pi for the living room. Prices below were read from live pages on 2026-12-19 unless marked EST. The fetch tool returns stored copies, so confirm price and stock at checkout.

### A. Master bedroom satellite (test unit)
| # | Item (exact name) | Price | Link | Why |
|---|---|---|---|---|
| 1 | reSpeaker XMOS XVF3800 with Case, 4-Mic Array (Seeed SKU 114993701; take the plain USB model, NOT the "with XIAO ESP32S3" one) | Seeed page shows only "10+: $58.99"; single price NOT confirmed. Plain USB board was $49.99 and case version $53.90 in July 2025 (CNX). Budget $59 | https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-4-Mic-Array-With-Case-p-6490.html | Echo-cancelled far-field mic so "stop" works over a ringing alarm |
| 2 | Small powered USB hub, 4 ports, with its own 5 V wall adapter (any reputable brand) | EST $15, NOT verified, no specific product checked | n/a | The Zero 2 W has one data USB port; hub powers the mic and speaker |
| 3 | Micro-USB OTG adapter or cable (micro-USB male to USB-A female) | EST $6, NOT verified | n/a | Zero's data port to the hub |
| 4 | Short USB-A to USB-C cable (XVF3800 has a USB-C port) | EST $6, NOT verified | n/a | Hub to the mic array |
| 5 | Speaker: use Kylar's own Pebble (nothing to buy). Spare if needed: Creative Pebble V2 USB-C, 3.5 mm AUX-in | $38.99 (Newegg, add-to-cart shown, stock not stated) | https://www.newegg.com/creative-pebble-v2-wired-2-0/p/N82E16836116214 | Only if Kylar's Pebble lacks a 3.5 mm cable. Check the model name on his speaker first |
Subtotal A: about $86 (if Seeed single price is $59).

### B. Living room mic and Pi
| # | Item | Price | Link | Why |
|---|---|---|---|---|
| 6 | Second reSpeaker XVF3800 (same as #1) | budget $59 | same link | Living-room mic |
| 7 | Raspberry Pi 5 4GB, board only (CanaKit PI5-4GB) | $110.00, "In Stock" on cached page. Adafruit lists $130, OUT of stock. Micro Center price hidden (member sign-in), store pickup only | https://www.canakit.com/raspberry-pi-5-4gb.html | Pi 5 handles the XVF3800 without the Zero worries (see below). Kitchen Pi 5 kit is already on the list above |
| 8 | 27 W USB-C power supply 5.1 V 5 A | EST $11 (the SANOOV one in the Nov 8 cart was $10.99; not rechecked) | n/a | Pi 5 needs 5 A |
| 9 | microSD 32 GB A2 | EST $8, NOT verified | n/a | Pi OS |
Subtotal B: about $188.

TOTAL if everything is bought: about $274 (verified parts: $110 Pi; the rest are budget figures). Cheaper plan: buy only A first, about $86, and test.

### What I could NOT verify
- Seeed single-unit price and live stock (page shows only a 10+ price and a shipping note: dispatch 1-2 business days after the product arrives; US warehouse ships to USA only). Seeed ships from the US warehouse only if stocked; a Saturday pickup is not possible, order online.
- Whether the echo cancellation covers sound played through the XVF3800's own 3.5 mm jack. Seeed's wiki lists AEC and the jack but does not say the jack is the AEC reference. Test this first with the Pebble plugged into the array.
- Pi Zero 2 W with the XVF3800: no page I could read names the combination. The Seeed wiki says it works as a USB Audio Class 2.0 device on Raspberry Pi OS (that page is for the XIAO version, which ships on I2S firmware and needs a USB firmware flash, so buy the plain USB model). The linux-voice-assistant README says its Respeaker Lite "currently has a problem with the Zero 2W" and recommends at least a Pi 3; a forum user says not to use a Zero 2 W for Wyoming. So the Zero may not keep up: keep the Pi 5 as the fallback.
- No powered-hub, cable, PSU or microSD product was checked live; those are estimates.
- Kylar's Pebble model (the listed Pebble V2 is USB-C powered with 3.5 mm AUX-in; the original may differ).

Bought items stay here under "Bought" with the date. Nothing is deleted.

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
