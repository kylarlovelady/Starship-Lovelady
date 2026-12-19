# VAD offline test on recent home mic clips (Sat 19 12:25)
## which VAD does HA's assist_pipeline use (names only)
/usr/src/homeassistant/homeassistant/components/assist_pipeline/audio_enhancer.py
microBeesPy                        0.3.5
pymicro_vad                        1.0.1
PyMicroBot                         0.0.23
webrtc-models                      0.3.0
## how the HA container was started (for the security update; no env values printed)
image=ghcr.io/home-assistant/home-assistant:stable restart=unless-stopped network=host privileged=true compose_project= compose_dir=
mount /home/kylarlovelady/homeassistant -> /config
mount /run/dbus -> /run/dbus

stable 2 months ago
## per clip: length, when HA-style rules would end the command (0.7 s of quiet after speech), share of last 3 s still above 0.5
1062511479214128-stt.wav clip=31s speech_started=0.1 would_end=None tail3s_above0.5=83% total_speech=26.8s
2325687895218270-stt.wav clip=17s speech_started=3.7 would_end=5.2 tail3s_above0.5=24% total_speech=1.6s
2328129555997638-stt.wav clip=47s speech_started=2.5 would_end=5.2 tail3s_above0.5=0% total_speech=2.2s
2328935697950071-stt.wav clip=16s speech_started=0.5 would_end=1.7 tail3s_above0.5=41% total_speech=6.1s
2330736215986430-stt.wav clip=9s speech_started=0.7 would_end=2.2 tail3s_above0.5=0% total_speech=0.8s
2330853655552628-stt.wav clip=17s speech_started=0.3 would_end=8.0 tail3s_above0.5=15% total_speech=7.3s
2331630216514639-stt.wav clip=50s speech_started=None would_end=None tail3s_above0.5=0% total_speech=0.0s
2344549888516030-stt.wav clip=12s speech_started=0.7 would_end=3.2 tail3s_above0.5=0% total_speech=1.9s
2344564851572886-stt.wav clip=12s speech_started=1.2 would_end=3.6 tail3s_above0.5=0% total_speech=1.7s
2346103853268268-stt.wav clip=31s speech_started=0.2 would_end=8.4 tail3s_above0.5=63% total_speech=22.6s
