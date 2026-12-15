# Why no reply (Tue 15 09:13)
## hub-satellite last 40 lines
Dec 15 09:11:01 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:04 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:07 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:10 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:13 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:16 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:19 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:22 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:25 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:28 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:31 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:34 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:37 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:40 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:43 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:46 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:50 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:53 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:56 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:11:59 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:02 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:05 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:08 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:11 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:14 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:17 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:20 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:23 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:26 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:29 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:32 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:35 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:38 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:41 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:44 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:47 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:50 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:53 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:56 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected
Dec 15 09:12:59 LoveladyMainAiHub bash[6256]: WARNING:root:Mic service disconnected

## openwakeword container last 25
INFO:root:Ready
INFO:root:Ready

## HA log, assist/wyoming/satellite lines

## audio devices
**** List of CAPTURE Hardware Devices ****
card 2: AC44 [MXL AC-44], device 0: USB Audio [USB Audio]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
**** List of PLAYBACK Hardware Devices ****
card 0: vc4hdmi0 [vc4-hdmi-0], device 0: MAI PCM i2s-hifi-0 [MAI PCM i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 1: vc4hdmi1 [vc4-hdmi-1], device 0: MAI PCM i2s-hifi-0 [MAI PCM i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0

## muted file?
ls: cannot access '/home/kylarlovelady/hub-dashboard/muted': No such file or directory

## satellite process
root        2695  0.0  0.3 273216 29824 ?        Ssl  Nov18  27:02 .venv/bin/python3 -m wyoming_piper --uri tcp://0.0.0.0:10200 --data-dir /data --voice en_US-lessac-medium
root        2878  0.0  0.1 893568 15248 ?        Sl   Nov18   3:48 .venv/bin/python3 -m wyoming_faster_whisper --uri tcp://0.0.0.0:10300 --data-dir /data --device cpu --model base-int8 --language en
root        2880  0.0  0.2 241360 19696 ?        Sl   Nov18   4:25 .venv/bin/python3 -m wyoming_openwakeword --uri tcp://0.0.0.0:10400 --uri tcp://0.0.0.0:10400 --preload-model alexa --threshold 0.8
kylarlo+    6235  0.0  0.0   7104  1632 ?        Ss   Nov18   0:00 /bin/bash /home/kylarlovelady/wyoming-satellite/run-hub.sh
kylarlo+    6236  0.0  0.0  21792  5616 ?        S    Nov18   0:00 python3 script/run --name main hub --debug-recording-dir /home/kylarlovelady/voice-data/home-mic --uri tcp://127.0.0.1:10700 --mic-co
kylarlo+    6256  0.0  0.2  45216 18800 ?        S    Nov18  33:09 /home/kylarlovelady/wyoming-satellite/.venv/bin/python3 -m wyoming_satellite --name main hub --debug-recording-dir /home/kylarlovelad
