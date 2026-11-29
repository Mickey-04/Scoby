# Architecture

## Components
- `audio.py`: captures mono float audio from the default microphone.
- `speech.py`: converts audio to text using faster-whisper.
- `llm.py`: sends prompts to Ollama's local `/api/chat` endpoint.
- `voice.py`: speaks responses using Windows/system voices through pyttsx3.
- `config.py`: loads local configuration and creates it from the safe example when absent.
- `app.py`: coordinates the interaction loop.

## Data flow
1. User starts a recording manually.
2. Audio is transcribed locally by Whisper.
3. The configured wake phrase is checked in the transcript.
4. Text after the wake phrase is sent to the local Ollama service.
5. The response is printed and optionally spoken.

## Security boundaries
- No external cloud AI API is configured.
- The app does not execute operating-system commands.
- The Ollama endpoint defaults to loopback (`127.0.0.1`).
- Local config is excluded from Git.

## Known limitations
- Wake phrase detection is transcript-based and only checked after manual recording.
- No conversation history is persisted.
- Audio-device selection and multilingual settings are not exposed in this starter.
- Model performance depends on local CPU/RAM and the selected model.
