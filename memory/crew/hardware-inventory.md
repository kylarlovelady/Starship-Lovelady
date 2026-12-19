# Hardware inventory = TINKER'S SHELF (one place for everything Kylar owns)
KYLAR: add anything here, or just tell Claude or Tinker by voice or text ("add X to the shelf"); Tinker files it into the table on the next run. Tinker reads this BEFORE any buy advice.

## Just added by Kylar (Tinker files these into the table below)
- (empty)

## Detail (Tinker, started 2026-12-19)
Built only from what the repo already says. Condition and exact models are blank until Kylar sends details or photos. No serial numbers, no keys.

| Device | Model / detail | Condition | Job | Upgrade options |
|---|---|---|---|---|
| Hub computer | Raspberry Pi 5 8 GB, "LoveladyMainAiHub", Pi OS 13, on Wi-Fi (not cable yet) | working | Home Assistant, Jarvis voice, Pi-hole, market agent, dashboards | Ethernet run, UPS, SSD |
| AI accelerator | Hailo-8 (benchmark 2026-11-06: YOLOv6n about 283 fps, about 1.8 W) | working | camera detection (no camera attached yet) | NoIR camera plus IR |
| Case | Pironman 5 (OLED, LEDs) | working | Pi 5 case; OLED planned as Jarvis's face | n/a |
| Storage | USB SSD | ? | local storage | bigger SSD for camera recording |
| Touch screen | GeekPi 10.1 in touch screen with its own Pi 5 4GB kit (kitchen screen project) | in build | kitchen/family dashboard | 3D-printed ASA shell |
| Satellite Pis | Pi Zero 2 W x3 in small clear cases (ordered Oct 16) | new, not set up | bedroom voice satellites (may be too weak; test) | Pi 5 if a Zero cannot keep up |
| Speakers | Creative Pebble V3 (VERIFIED by Kylar's Amazon order, 2026-12-19; order badge shows 4 sets) | owned | one per satellite | 3D-printed enclosure with screen |
| Dongle mics | tiny USB dongle mics x3 | poor | SPARE SHELF | none |
| Room mic | MXL AC-44 USB boundary mic | poor fit, no echo cancel | home mic on the hub | replaced by XVF3800 plan |
| Cameras | Blink (planned integration); none on the Pi | ? | doorbell, security | NoIR + IR camera for living room |
| Lights | Philips Hue | working | HA lighting | n/a |
| Thermostat | Amazon thermostat (model unknown) | ? | HA | n/a |
| Locks | door locks (models unknown) | ? | HA | n/a |
| Desktop | PC with RTX 2060 | working | big PC; local AI/tests | 24-32 GB GPU build in living-room project |
| Laptop, iPad (Warren's), Sharee's iPhone, Kylar's iPhone | models unknown | ? | clients | n/a |
| Printer | Bambu 3D printer | working | enclosures, cases | n/a |
| Kitchen Pi | Pi 5 4GB kit (SANOOV, active cooler, vented case) with 27W 5.1V 5A GaN supply (in cart Nov 8) | in build | brain for the GeekPi screen | n/a |
| Game handheld | Steam Deck LCD | working | personal | n/a |
| Old phone | Galaxy Note 20 Ultra | spare | Starship terminal/camera node idea | n/a |

## Spare-parts shelf
- 3 tiny USB dongle mics: poor pickup, no echo cancel. Reuse: bench tests, a cheap mic for a non-voice sensor job.

## Updated 2026-12-19 (Tinker)
Added kitchen Pi 5 4GB kit and Steam Deck from the buy-list "already have" section. Nothing bought yet; the Saturday items are in buy-list.md.

## Open questions for Kylar
Pebble exact model; thermostat and lock models; laptop model; USB SSD size.
- 2026-12-19 (Kylar): owns SD cards for all the Pis (reflash for Pi 5s). Never list an SD card as a purchase.

- 2026-12-19 (Kylar photos): Thermostat: Amazon Smart Thermostat, model S6ED3R, FCC 2AVAK-7246, 24 VAC (Alexa-controlled). Speakers: Creative Pebble white, USB-C power cable end (Pebble V3 likely; Tinker confirm 3.5 mm in and USB-C power on the model page).
- 2026-12-19 VERIFIED: Thermostat S6ED3R = Amazon Smart Thermostat, 1st generation (2021), built with Honeywell Home technology, Alexa-controlled, 24 V 0.2 A, 2.4 GHz Wi-Fi (Amazon safety page, Ring product page, retailer listings). Home Assistant route reported by users: Homebridge Alexa plugin into HomeKit into HA (full entities), or the Alexa Media Player integration (can control, cannot read data back). NOT CONFIRMED: which route works best for Kylar; Echo to test.
- 2026-12-19 VERIFIED: Creative Pebble V3 = USB-C powered (audio and power), 3.5 mm AUX-in, Bluetooth 5.0, volume knob plus gain switch, USB-C to USB-A adapter included; Creative says best with 10 W USB-C or 5 V 2 A. NOT CONFIRMED: that all 3 of Kylar's are V3 (the photo shows a USB-C cable end); whether a Pi Zero hub port or Pi 5 port gives enough power for high gain. Tinker to check.
- 2026-12-19 CORRECTION (Kylar, who owns them): the Pebbles are USB-A powered with NO aux input. This overrides the earlier 'Pebble V3 likely' note: the exact Pebble model is NOT CONFIRMED (a USB-C cable seen in the photo may be a different cable). OPEN for Tinker: (1) identify the exact model from Creative's pages (original Pebble, V2 or other) and whether it takes audio over USB; (2) VERIFY how the reSpeaker XVF3800 does echo cancelling: does the speaker have to be driven from the array's own 3.5 mm output or USB playback for AEC to work? If it needs the jack and these speakers cannot use it, say which speaker to buy instead (pick, confidence, price).
- 2026-12-19 PHOTO of a Pebble underside (Kylar): slide switch labeled 'A < GAIN > H', serial sticker, white body, no model name printed (serial NOT written here). VERIFIED: Creative's V2 and V3 pages both describe a built-in gain switch, and a V3 owner post (elevenforum) says its switch is A (Auto) and H (High Gain). NOT CONFIRMED: V2 vs V3 vs older model. V2 and V3 both list USB-C plus a 3.5 mm aux-in, which conflicts with Kylar's 'USB-A, no aux', so Tinker must reconcile (cable end, jack on the back).
- 2026-12-19 PHOTO 2 (Kylar): right speaker (marked R) has the cable exit AND a small round hole beside it that looks like a 3.5 mm jack (seen in photo, size not measured). Left speaker (L) is joined by a thin cable. This points to a V2/V3-type Pebble with aux-in, which contradicts 'no aux'. Still NOT CONFIRMED: exact model, and the plug type on the far end of the thick white cable (USB-A vs USB-C). Tinker to settle.
- 2026-12-19 VERIFIED from Kylar's Amazon order screenshot (all 'Delivered October 18'): Creative Pebble V3 2.0 USB-C desktop speakers (badge 4); Raspberry Pi 5 8GB model SC1112; Pironman 5 NVMe case; Patriot P320 256GB NVMe M.2; SunFounder USB 2.0 mini microphone (badge 3, cheap USB mics, already owned); Samsung 32GB EVO Plus microSD (badge 3); 5V micro-USB power supply replacement (badge 3, name cut off); SB Premium Clear Case for Raspberry Pi (name cut off, which Pi NOT CONFIRMED). This resolves the Pebble model: V3. V3 ships with a USB-C to USB-A converter (explains 'USB-A') and has a 3.5 mm AUX-in (the round hole). Tinker: do not list any of these as purchases; still verify the XVF3800 echo-cancel path with the V3 aux-in.
- 2026-12-19 (Tinker run): Creative family page (stored copy) confirms Pebble V3 = USB-C audio and power, 3.5 mm aux-in, Bluetooth; so Kylar's V3 Pebbles can plug into the XVF3800's 3.5 mm output jack by aux cable (cable NOT in the inventory; check for a short 3.5 mm male-to-male cable). Original Pebble and Pebble Plus are the USB-A-power models; V2 and SE are USB-C power plus aux.
- 2026-12-19 (Tinker, Kylar-correction run): Creative V3 page VERIFIED (stored copy): USB-C audio and power, 3.5 mm aux-in, USB-C to USB-A converter included, aux cable NOT included. Kylar's 'USB-A, no aux' is NOT CONFIRMED against any Pebble page; likely the converter. To buy/check: a short 3.5 mm male-to-male cable (not on the shelf).
