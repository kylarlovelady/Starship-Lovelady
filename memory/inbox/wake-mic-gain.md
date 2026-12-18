# wake / mic gain look (Fri 18 16:22)
## run-hub.sh
#!/bin/bash
cd ~/wyoming-satellite
script/run \
--name 'main hub' \
--debug-recording-dir '/home/kylarlovelady/voice-data/home-mic' \
--uri 'tcp://127.0.0.1:10700' \
--mic-command '/home/kylarlovelady/hub-mic.py plughw:CARD=AC44,DEV=0' \
--snd-command 'aplay -D plughw:2,0 -r 22050 -c 1 -f S16_LE -t raw' \
--wake-uri 'tcp://127.0.0.1:10400' \
--wake-word-name 'hey_jarvis' \
--detect-command 'bash -c "echo idle > /tmp/hub-state"' \
--detection-command 'bash -c "pkill -x aplay; echo listening > /tmp/hub-state; curl -s -m 2 -X POST -d wake http://127.0.0.1:8080/event/wake > /dev/null"' \
--stt-stop-command 'bash -c "echo thinking > /tmp/hub-state"' \
--transcript-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/transcript > /dev/null"' \
--synthesize-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/synthesize > /dev/null"' \
--tts-start-command 'bash -c "echo speaking > /tmp/hub-state"' \
--tts-stop-command 'bash -c "echo idle > /tmp/hub-state; curl -s -m 2 -X POST -d done http://127.0.0.1:8080/event/done > /dev/null"' \
--error-command 'bash -c "echo idle > /tmp/hub-state"'
## satellite options (mic / vad / timeout)
usage: __main__.py [-h] [--mic-uri MIC_URI] [--mic-command MIC_COMMAND]
                   [--mic-command-rate MIC_COMMAND_RATE]
                   [--mic-command-width MIC_COMMAND_WIDTH]
                   [--mic-command-channels MIC_COMMAND_CHANNELS]
                   [--mic-command-samples-per-chunk MIC_COMMAND_SAMPLES_PER_CHUNK]
                   [--mic-volume-multiplier MIC_VOLUME_MULTIPLIER]
                   [--mic-noise-suppression {0,1,2,3,4}]
                   [--mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}]
                   [--mic-seconds-to-mute-after-awake-wav MIC_SECONDS_TO_MUTE_AFTER_AWAKE_WAV]
                   [--mic-no-mute-during-awake-wav]
                   [--mic-channel-index MIC_CHANNEL_INDEX] [--snd-uri SND_URI]
                   [--snd-volume-multiplier SND_VOLUME_MULTIPLIER]
                   [--wake-uri WAKE_URI]
                   [--wake-word-name name [pipeline ...]]
                   [--wake-command WAKE_COMMAND]
                   [--wake-command-rate WAKE_COMMAND_RATE]
                   [--wake-command-width WAKE_COMMAND_WIDTH]
                   [--wake-command-channels WAKE_COMMAND_CHANNELS]
                   [--wake-refractory-seconds WAKE_REFRACTORY_SECONDS] [--vad]
                   [--vad-threshold VAD_THRESHOLD]
                   [--vad-trigger-level VAD_TRIGGER_LEVEL]
                   [--vad-buffer-seconds VAD_BUFFER_SECONDS]
                   [--vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT]
                   [--awake-wav AWAKE_WAV] [--done-wav DONE_WAV]
  --mic-uri MIC_URI     URI of Wyoming microphone service
  --mic-command MIC_COMMAND
  --mic-command-rate MIC_COMMAND_RATE
                        Sample rate of mic-command (hertz, default: 16000)
  --mic-command-width MIC_COMMAND_WIDTH
                        Sample width of mic-command (bytes, default: 2)
  --mic-command-channels MIC_COMMAND_CHANNELS
                        Sample channels of mic-command (default: 1)
  --mic-command-samples-per-chunk MIC_COMMAND_SAMPLES_PER_CHUNK
                        Sample per chunk for mic-command (default: 1024)
  --mic-volume-multiplier MIC_VOLUME_MULTIPLIER
  --mic-noise-suppression {0,1,2,3,4}
  --mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}
  --mic-seconds-to-mute-after-awake-wav MIC_SECONDS_TO_MUTE_AFTER_AWAKE_WAV
                        Seconds to mute microphone after awake wav is finished
  --mic-no-mute-during-awake-wav
                        Don't mute the microphone while awake wav is being
  --mic-channel-index MIC_CHANNEL_INDEX
  --snd-volume-multiplier SND_VOLUME_MULTIPLIER
  --wake-uri WAKE_URI   URI of Wyoming wake word detection service
  --wake-word-name name [pipeline ...]
                        Name of wake word to listen for and optional pipeline
                        name to run (requires --wake-uri)
  --wake-command WAKE_COMMAND
                        Program to run for wake word detection
  --wake-command-rate WAKE_COMMAND_RATE
                        Sample rate of wake-command (hertz, default: 16000)
  --wake-command-width WAKE_COMMAND_WIDTH
                        Sample width of wake-command (bytes, default: 2)
  --wake-command-channels WAKE_COMMAND_CHANNELS
                        Sample channels of wake-command (default: 1)
  --wake-refractory-seconds WAKE_REFRACTORY_SECONDS
                        Seconds after a wake word detection before another
  --vad                 Wait for speech before streaming audio
  --vad-threshold VAD_THRESHOLD
  --vad-trigger-level VAD_TRIGGER_LEVEL
  --vad-buffer-seconds VAD_BUFFER_SECONDS
  --vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT
                        wake word isn't detected
                        Command to run when wake word detection starts
                        Command to run when wake word is detected
  --awake-wav AWAKE_WAV
                        WAV file to play when wake word is detected
## USB mic mixer
Simple mixer control 'Mic',0
Simple mixer control 'Mic',0
  Capabilities: cvolume cswitch cswitch-joined
  Capture channels: Front Left - Front Right
  Limits: Capture 0 - 36
  Front Left: Capture 36 [100%] [12.00dB] [on]
  Front Right: Capture 36 [100%] [12.00dB] [on]
amixer: Unable to find simple control 'Capture',0

## openwakeword args
docker_run.sh --uri tcp://0.0.0.0:10400 --preload-model hey_jarvis --trigger-level 3 --threshold 0.9
