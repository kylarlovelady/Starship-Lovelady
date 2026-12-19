# Satellite VAD and noise check (Sat 19 06:25)
## HA version (container image label / python)
2026.10.2
## satellite run script flags (names only, no secrets in this file)
--name 'main hub' 
--debug-recording-dir '/home/kylarlovelady/voice-data/home-mic' 
--uri 'tcp://127.0.0.1:10700' 
--mic-command '/home/kylarlovelady/hub-mic.py plughw:CARD=AC44,DEV=0' 
--mic-volume-multiplier 2.5 
--snd-command 'aplay -D plughw:2,0 -r 22050 -c 1 -f S16_LE -t raw' 
--wake-uri 'tcp://127.0.0.1:10400' 
--wake-word-name 'hey_jarvis' 
--detect-command 'bash -c "echo idle > /tmp/hub-state"' 
--detection-command 'bash -c "pkill -x aplay; echo listening > /tmp/hub-state; curl -s -m 2 -X POST -d wake http://127.0.0.1:8080/event/wake > /dev/null"' 
--stt-stop-command 'bash -c "echo thinking > /tmp/hub-state"' 
--transcript-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/transcript > /dev/null"' 
--synthesize-command 'bash -c "curl -s -m 2 -X POST --data-binary @- http://127.0.0.1:8080/event/synthesize > /dev/null"' 
--tts-start-command 'bash -c "echo speaking > /tmp/hub-state"' 
--tts-stop-command 'bash -c "echo idle > /tmp/hub-state; curl -s -m 2 -X POST -d done http://127.0.0.1:8080/event/done > /dev/null"' 
--error-command 'bash -c "echo idle > /tmp/hub-state"'
## 64-bit OS?
aarch64
64
## silero VAD installed in satellite venv?
wyoming           1.5.4
wyoming_satellite 1.4.1   /home/kylarlovelady/wyoming-satellite
## satellite --help mentions of vad / noise / gain
                   [--mic-noise-suppression {0,1,2,3,4}]
                   [--mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}]
                   [--wake-refractory-seconds WAKE_REFRACTORY_SECONDS] [--vad]
                   [--vad-threshold VAD_THRESHOLD]
                   [--vad-trigger-level VAD_TRIGGER_LEVEL]
                   [--vad-buffer-seconds VAD_BUFFER_SECONDS]
                   [--vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT]
                   [--stt-stop-command STT_STOP_COMMAND]
  --mic-noise-suppression {0,1,2,3,4}
  --mic-auto-gain {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}
  --vad                 Wait for speech before streaming audio
  --vad-threshold VAD_THRESHOLD
  --vad-trigger-level VAD_TRIGGER_LEVEL
  --vad-buffer-seconds VAD_BUFFER_SECONDS
  --vad-wake-word-timeout VAD_WAKE_WORD_TIMEOUT
  --stt-stop-command STT_STOP_COMMAND
## noise per clip: overall RMS, first 1 s RMS (speech not started), last 2 s RMS (should be quiet if the tail is silence)
1062511479214128-stt.wav 31s rms_all=653 first1s=756 last2s=873 quietest_s=414 loud_seconds=12
2325687895218270-stt.wav 17s rms_all=3033 first1s=54 last2s=4796 quietest_s=51 loud_seconds=12
2328129555997638-stt.wav 47s rms_all=901 first1s=202 last2s=226 quietest_s=50 loud_seconds=27
2328935697950071-stt.wav 16s rms_all=513 first1s=787 last2s=406 quietest_s=144 loud_seconds=12
2330736215986430-stt.wav 9s rms_all=665 first1s=1181 last2s=405 quietest_s=334 loud_seconds=4
2330853655552628-stt.wav 17s rms_all=662 first1s=1232 last2s=298 quietest_s=279 loud_seconds=12
2331630216514639-stt.wav 50s rms_all=203 first1s=52 last2s=181 quietest_s=50 loud_seconds=25
2344549888516030-stt.wav 12s rms_all=467 first1s=855 last2s=54 quietest_s=52 loud_seconds=3
2344564851572886-stt.wav 12s rms_all=621 first1s=54 last2s=670 quietest_s=54 loud_seconds=8
2346103853268268-stt.wav 31s rms_all=682 first1s=487 last2s=422 quietest_s=282 loud_seconds=13
