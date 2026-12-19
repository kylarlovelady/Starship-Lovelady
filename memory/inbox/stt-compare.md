# STT cloud vs local (Sat 19 05:19)
clip: /home/kylarlovelady/voice-data/home-mic/2344564851572886-stt.wav (370732 bytes)
LOCAL whisper run 1: 8.39s for 11.6s of audio -> ' Set a timer for one minute.'
LOCAL whisper run 2: 6.98s for 11.6s of audio -> ' Set a timer for one minute.'
CLOUD phone brain run 1 (cloud STT + answer + voice, whole POST): 5.74s, 42883 bytes back
CLOUD phone brain run 2 (cloud STT + answer + voice, whole POST): 3.03s, 45182 bytes back
## last 2 conversation timings
{'t': 1797679202.6745784, 'sid': 'siri', 'heard_raw': 'Set a timer for one minute.'}
{'t': 1797679204.3219004, 'sid': 'siri', 'who': 'owner', 'heard': 'Set a timer for one minute.', 'reply': "I can't set timers directly. Please use your phone", 'secs': 1.6, 'times': {'stt': 1.38, 'llm': 1.15, 'tts': 0.49}}
## HA pipeline (names only)
pipeline: {'name': 'Jarvis', 'stt_engine': 'stt.faster_whisper', 'stt_language': 'en', 'tts_engine': 'tts.elevenlabs_text_to_speech', 'conversation_engine': 'conversation.jarvis_hub_01m6nbcemq337qsks5bcrgbpx1'}
.storage writable by this user: False
openai_conversation options: {}
openai_whisper_cloud options: {'model': 'gpt-4o-transcribe', 'streaming_upload': True, 'temperature': 0.0}
## HA image
homeassistant ghcr.io/home-assistant/home-assistant:stable
## load
 05:20:04 up 30 days, 18:02,  2 users,  load average: 5.16, 3.41, 2.95
