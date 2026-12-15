# wake models (Tue 15 10:40)
## container args
docker_run.sh --uri tcp://0.0.0.0:10400 --preload-model alexa --threshold 0.9
## image options
usage: __main__.py [-h] [--uri URI] [--custom-model-dir CUSTOM_MODEL_DIR]
                   [--threshold THRESHOLD] [--trigger-level TRIGGER_LEVEL]
                   [--refractory-seconds REFRACTORY_SECONDS]
                   [--version] [--model MODEL] [--models-dir MODELS_DIR]
                   [--preload-model PRELOAD_MODEL] [--output-dir OUTPUT_DIR]
  --custom-model-dir CUSTOM_MODEL_DIR
                        Path to directory with custom wake word models
  --threshold THRESHOLD
                        Wake word model threshold (0.0-1.0, default: 0.5)
  --trigger-level TRIGGER_LEVEL
  --refractory-seconds REFRACTORY_SECONDS
  --model MODEL         Deprecated
  --models-dir MODELS_DIR
  --preload-model PRELOAD_MODEL
## built-in models
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/embedding_model.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/hey_mycroft.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/melspectrogram.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/hey_rhasspy.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/okay_nabu.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/alexa.tflite
/usr/src/.venv/lib/python3.11/site-packages/pyopen_wakeword/models/hey_jarvis.tflite
