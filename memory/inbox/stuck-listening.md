# Stuck listening (Tue 15 10:04)
state file: idle (changed 161 s ago)
## sound cards
 0 [vc4hdmi0       ]: vc4-hdmi - vc4-hdmi-0
                      vc4-hdmi-0
 1 [vc4hdmi1       ]: vc4-hdmi - vc4-hdmi-1
                      vc4-hdmi-1
 2 [V3             ]: USB-Audio - Pebble V3
                      ACTIONS Pebble V3 at usb-xhci-hcd.0-2, full speed
 3 [AC44           ]: USB-Audio - MXL AC-44
                      MXL MXL AC-44 at usb-xhci-hcd.1-2.2, full speed
card 0: vc4hdmi0 [vc4-hdmi-0], device 0: MAI PCM i2s-hifi-0 [MAI PCM i2s-hifi-0]
card 1: vc4hdmi1 [vc4-hdmi-1], device 0: MAI PCM i2s-hifi-0 [MAI PCM i2s-hifi-0]
card 2: V3 [Pebble V3], device 0: USB Audio [USB Audio]
## satellite log, since 09:25
Dec 15 09:59:57 LoveladyMainAiHub bash[3180415]: WARNING:root:Event(type='error', data={'text': "Text-to-speech engine tts.elevenlabs_text_to_speech does not support language en or options {'voice': '
Dec 15 09:59:57 LoveladyMainAiHub bash[3180415]: INFO:root:Waiting for wake word
Dec 15 10:00:20 LoveladyMainAiHub bash[3180415]: WARNING:root:Event(type='error', data={'text': "Text-to-speech engine tts.elevenlabs_text_to_speech does not support language en or options {'voice': '
Dec 15 10:00:20 LoveladyMainAiHub bash[3180415]: INFO:root:Waiting for wake word
Dec 15 10:01:08 LoveladyMainAiHub systemd[1]: Stopping hub-satellite.service - Wyoming satellite (main hub)...
Dec 15 10:01:08 LoveladyMainAiHub systemd[1]: hub-satellite.service: Deactivated successfully.
Dec 15 10:01:08 LoveladyMainAiHub systemd[1]: Stopped hub-satellite.service - Wyoming satellite (main hub).
Dec 15 10:01:08 LoveladyMainAiHub systemd[1]: hub-satellite.service: Consumed 21.694s CPU time.
Dec 15 10:01:08 LoveladyMainAiHub systemd[1]: Started hub-satellite.service - Wyoming satellite (main hub).
Dec 15 10:01:08 LoveladyMainAiHub bash[3325707]: INFO:root:Recording audio to /home/kylarlovelady/voice-data/home-mic
Dec 15 10:01:08 LoveladyMainAiHub bash[3325707]: INFO:root:Ready
Dec 15 10:01:09 LoveladyMainAiHub bash[3325707]: INFO:root:Connected to services
Dec 15 10:01:21 LoveladyMainAiHub bash[3325707]: INFO:root:Connected to server
Dec 15 10:01:21 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
## HA assist log, last 40m
## recent clips
total 2704428
-rw-r--r-- 1 kylarlovelady kylarlovelady          0 Dec 15 10:01 2328213200482772-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady    1517612 Dec 15 10:01 2328129555997638-stt.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady          0 Dec 15 10:00 2328152798615053-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady      64044 Dec 15 10:00 2328129555997638-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady     540716 Dec 15 10:00 2325687895218270-stt.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady      64044 Dec 15 09:59 2325687895218270-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady          0 Dec 13 22:45 2201247792613884-wake.wav
## whisper/piper containers
openwakeword Up 3 weeks
whisper Up 3 weeks (healthy)
piper Up 3 weeks (healthy)
