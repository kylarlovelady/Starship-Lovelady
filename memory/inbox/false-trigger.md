# False trigger review (Tue 15 10:31)
## wake-log rows today
09:19:16 {'label': 'empty', 'wake': None, 'stt': None}
10:00:20 {'label': 'command', 'wake': {'secs': 2.0, 'speech': 41, 'near': 41, 'floor': 962}, 'stt': {'secs': 47.4, 'speech': 11, 'near': 9, 'floor': 48}}
10:01:21 {'label': 'empty', 'wake': None, 'stt': None}
10:00:20 {'label': 'empty', 'wake': None, 'stt': None}
10:13:23 {'label': 'empty', 'wake': None, 'stt': None}
10:25:07 {'label': 'empty', 'wake': None, 'stt': None}
## satellite events since 10:00 (no mic spam)
Dec 15 10:00:20 LoveladyMainAiHub bash[3180415]: WARNING:root:Event(type='error', data={'text': "Text-to-speech engine tts.elevenlabs_text_to_speech does not support language en or options {'voice': 'nPczCjzI2d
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
Dec 15 10:13:02 LoveladyMainAiHub bash[3325707]: INFO:root:Disconnected from server
Dec 15 10:13:23 LoveladyMainAiHub bash[3325707]: INFO:root:Connected to server
Dec 15 10:13:23 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
Dec 15 10:25:07 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
Dec 15 10:25:12 LoveladyMainAiHub bash[3409427]: Playing raw data 'stdin' : Signed 16 bit Little Endian, Rate 22050 Hz, Mono
## wake word threshold
threshold 0.8
## stt clip lengths today
14:58 49s
09:42 67s
11:09 6s
14:45 10s
08:09 72s
11:34 41s
14:25 40s
15:33 14s
16:06 17s
16:12 12s
16:19 13s
08:12 14s
## satellite vad / timeout options
                   [--mic-volume-multiplier MIC_VOLUME_MULTIPLIER]
                   [--mic-noise-suppression {0,1,2,3,4}]
                   [--mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}]
                   [--snd-volume-multiplier SND_VOLUME_MULTIPLIER]
                   [--wake-refractory-seconds WAKE_REFRACTORY_SECONDS] [--vad]
                   [--vad-threshold VAD_THRESHOLD]
                   [--vad-trigger-level VAD_TRIGGER_LEVEL]
                   [--vad-buffer-seconds VAD_BUFFER_SECONDS]
                   [--vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT]
  --mic-volume-multiplier MIC_VOLUME_MULTIPLIER
  --mic-noise-suppression {0,1,2,3,4}
  --mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}
  --snd-volume-multiplier SND_VOLUME_MULTIPLIER
  --vad                 Wait for speech before streaming audio
  --vad-threshold VAD_THRESHOLD
  --vad-trigger-level VAD_TRIGGER_LEVEL
  --vad-buffer-seconds VAD_BUFFER_SECONDS
  --vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT
