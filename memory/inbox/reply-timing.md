# Reply timing (Tue 15 14:16)
clip: /home/kylarlovelady/voice-data/home-mic/2330736215986430-stt.wav (282668 bytes)
whisper local run 1: 6.84s for 8.8s of audio -> ' What time is it?'
whisper local run 2: 6.86s for 8.8s of audio -> ' What time is it?'
## brain /ask x3
tasks/queue/181-time-the-reply.sh: line 30: /usr/bin/time: No such file or directory
tasks/queue/181-time-the-reply.sh: line 30: /usr/bin/time: No such file or directory
tasks/queue/181-time-the-reply.sh: line 30: /usr/bin/time: No such file or directory
## brain /ask with audio (includes the ElevenLabs voice, same call the phone uses)
tasks/queue/181-time-the-reply.sh: line 32: /usr/bin/time: No such file or directory
tasks/queue/181-time-the-reply.sh: line 32: /usr/bin/time: No such file or directory
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import json; d=json.load(open('/tmp/ask2.out')); print({k:(v if not isinstance(v,(str,list,dict)) or len(str(v))<200 else str(v)[:120]) for k,v in d.items() if k!='audio_b64'})
## load
 14:16:49 up 27 days,  2:59,  2 users,  load average: 4.73, 3.08, 2.69
