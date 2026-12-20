# Clip length cause + cloud STT options (Sat 19 18:25)
## (a) satellite code: where streaming stops (line numbers)
15:from wyoming.asr import Transcript
35:from wyoming.vad import VoiceStarted, VoiceStopped
103:        if settings.debug_recording_dir:
105:                settings.debug_recording_dir,
110:                settings.debug_recording_dir, "stt"
293:        elif VoiceStopped.is_type(event.type):
296:        elif Transcript.is_type(event.type):
299:            await self.trigger_transcript(Transcript.from_event(event))
864:    async def trigger_transcript(self, transcript: Transcript) -> None:
979:        self.is_streaming = False
991:            self.is_streaming = True
996:            self.is_streaming = False
1002:        elif Transcript.is_type(event.type) or Error.is_type(event.type):
1007:            if Transcript.is_type(event.type):
1018:        if (not self.is_streaming) or self.microphone_muted:
1045:        self.is_streaming = False
1078:            Transcript.is_type(event.type)
1086:            self.is_streaming = False
1115:            self.is_streaming
1120:            self.is_streaming = False
1133:        if not self.is_streaming:
1150:            self.is_streaming = True
1182:        if self.is_streaming:
1206:        self.is_streaming = False
1218:        self._debug_recording_timestamp: Optional[int] = None
1238:        elif Transcript.is_type(event.type):
1246:            self.is_streaming = False
1256:            self.is_streaming = False
1271:                    self._debug_recording_timestamp = time.monotonic_ns()
1274:                            timestamp=self._debug_recording_timestamp
1280:        self.is_streaming = False
1310:        if self.is_streaming:
1323:        if self.is_streaming or (self.server_id is None):
1344:                self.stt_audio_writer.start(timestamp=self._debug_recording_timestamp)
1348:            self.is_streaming = True
## (b1) STT entities in the HA registry (entity, platform, disabled flag)
## (b2) config entries for those platforms (domain, title, disabled; nothing from data/options)
## (b3) custom components installed
hacs
jarvis_hub
openai_whisper_cloud
## (b4) HA log: STT / whisper / openai / elevenlabs problems, last 20
2026-12-15 10:58:12.370 WARNING (SyncWorker_0) [homeassistant.loader] We found a custom integration openai_whisper_cloud which has not been tested by Home Assistant. This component might cause stability problems, be sure to disable it if you experience issues 
## (c) satellite log, recent stream/transcript lines (last 25)
Dec 18 16:25:02 LoveladyMainAiHub bash[80779]: subprocess.CalledProcessError: Command '['/home/kylarlovelady/wyoming-satellite/.venv/bin/python3', '-m', 'wyoming_satellite', '--name', 'main hub', '--debug-recording-dir',
(done)
