# satellite lines (Tue 15 10:37)
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]:   File "/home/kylarlovelady/wyoming-satellite/script/run", line 12, in <module>
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]:     subprocess.check_call([context.env_exe, "-m", "wyoming_satellite"] + sys.argv[1:])
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]:     ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]:   File "/usr/lib/python3.13/subprocess.py", line 419, in check_call
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]:     raise CalledProcessError(retcode, cmd)
Dec 15 09:19:03 LoveladyMainAiHub bash[6236]: subprocess.CalledProcessError: Command '['/home/kylarlovelady/wyoming-satellite/.venv/bin/python3', '-m', 'wyoming_satellite', '--name', 'main hub', '--de
Dec 15 09:19:03 LoveladyMainAiHub systemd[1]: hub-satellite.service: Main process exited, code=exited, status=1/FAILURE
Dec 15 09:19:03 LoveladyMainAiHub systemd[1]: hub-satellite.service: Failed with result 'exit-code'.
Dec 15 09:19:06 LoveladyMainAiHub systemd[1]: hub-satellite.service: Scheduled restart job, restart counter is at 7.
Dec 15 09:19:16 LoveladyMainAiHub bash[3180415]: INFO:root:Waiting for wake word
Dec 15 09:59:57 LoveladyMainAiHub bash[3180415]: WARNING:root:Event(type='error', data={'text': "Text-to-speech engine tts.elevenlabs_text_to_speech does not support language en or options {'voice': '
Dec 15 09:59:57 LoveladyMainAiHub bash[3180415]: INFO:root:Waiting for wake word
Dec 15 10:00:20 LoveladyMainAiHub bash[3180415]: WARNING:root:Event(type='error', data={'text': "Text-to-speech engine tts.elevenlabs_text_to_speech does not support language en or options {'voice': '
Dec 15 10:00:20 LoveladyMainAiHub bash[3180415]: INFO:root:Waiting for wake word
Dec 15 10:01:21 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
Dec 15 10:13:23 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
Dec 15 10:25:07 LoveladyMainAiHub bash[3325707]: INFO:root:Waiting for wake word
Dec 15 10:25:12 LoveladyMainAiHub bash[3409427]: Playing raw data 'stdin' : Signed 16 bit Little Endian, Rate 22050 Hz, Mono
Dec 15 10:34:02 LoveladyMainAiHub bash[3325707]: WARNING:root:Wake service disconnected
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]: Traceback (most recent call last):
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]:   File "/home/kylarlovelady/wyoming-satellite/script/run", line 12, in <module>
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]:     subprocess.check_call([context.env_exe, "-m", "wyoming_satellite"] + sys.argv[1:])
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]:     ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]:   File "/usr/lib/python3.13/subprocess.py", line 419, in check_call
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]:     raise CalledProcessError(retcode, cmd)
Dec 15 10:34:08 LoveladyMainAiHub bash[3325684]: subprocess.CalledProcessError: Command '['/home/kylarlovelady/wyoming-satellite/.venv/bin/python3', '-m', 'wyoming_satellite', '--name', 'main hub', '-
Dec 15 10:34:08 LoveladyMainAiHub systemd[1]: hub-satellite.service: Main process exited, code=exited, status=1/FAILURE
Dec 15 10:34:08 LoveladyMainAiHub systemd[1]: hub-satellite.service: Failed with result 'exit-code'.
Dec 15 10:34:12 LoveladyMainAiHub systemd[1]: hub-satellite.service: Scheduled restart job, restart counter is at 1.
Dec 15 10:34:21 LoveladyMainAiHub bash[3440987]: INFO:root:Waiting for wake word
## last debug clips
total 2705052
-rw-r--r-- 1 kylarlovelady kylarlovelady          0 10:34:21 2330193773539455-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady          0 10:25:07 2329639757018374-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady     505900 10:25:07 2328935697950071-stt.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady      64044 10:24:52 2328935697950071-wake.wav
-rw-r--r-- 1 kylarlovelady kylarlovelady      64044 10:13:23 2328213200482772-wake.wav
