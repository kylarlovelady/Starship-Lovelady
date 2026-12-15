# Jarvis latency (Tue 15 10:49)
## trace.jsonl last 6 (trimmed)
{"t": 1793879696.143, "sid": "phes14a5", "kind": "state", "frm": "follow", "to": "idle", "why": "hung up: you ended it"}
{"t": 1793879702.343, "sid": "phes14a5", "kind": "client", "what": "page_hidden", "info": ""}
{"t": 1793908400.344, "sid": "phtnri1w", "kind": "client", "what": "page_hidden", "info": ""}
{"t": 1793908429.312, "sid": "phtnri1w", "kind": "client", "what": "page_visible", "info": ""}
{"t": 1793908431.636, "sid": "phtnri1w", "kind": "client", "what": "page_hidden", "info": ""}
{"t": 1794019030.422, "sid": "phtnri1w", "kind": "client", "what": "page_hidden", "info": ""}
## conversations last 4 keys+timings
{'t': 1795011174.3943002, 'sid': 'siri', 'who': 'owner', 'heard': "That's okay, that's not what.  I wish she was trying to be m", 'reply': "Sounds like you're feeling a bit disappointed. What's on you", 'secs': 3.1, 'times': {'llm': 3.1}}
{'t': 1795019906.5294635, 'sid': 'siri', 'who': 'owner', 'heard': 'We got lucky because when Richard and I were building our ho', 'reply': 'Sounds like a smart connection that paid off during your hou', 'secs': 2.8, 'times': {'llm': 2.84}}
{'t': 1797351911.6879773, 'sid': 'siri', 'who': 'owner', 'heard': 'Now, has that hoped?', 'reply': 'Can you clarify what you mean by "hoped"? Are you asking if ', 'secs': 3.3, 'times': {'llm': 3.24}}
{'t': 1797353165.7090867, 'sid': 'siri', 'who': 'owner', 'heard': "Can you set a timer for 10 seconds?  Oh, like crazy.  We're ", 'reply': "I can't set timers directly. You might want to use a timer o", 'secs': 2.2, 'times': {'llm': 2.17}}
## whisper container cmd
   4:41 .venv/bin/python3 -m wyoming_faster_whisper --uri tcp://0.0.0.0:10300 --data-dir /data --device cpu --model base-int8 --language en
## load
 10:49:02 up 26 days, 23:31,  2 users,  load average: 2.67, 2.64, 2.71
## HA times, last 15m
