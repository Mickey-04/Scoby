# SCOBY — Personal Local AI Voice Assistant

SCOBY is a modular, privacy-conscious desktop voice-assistant starter project built with Python. It connects local speech recognition, a locally hosted language model through Ollama, and text-to-speech.

> **Project status:** This is an independently authored reference implementation, not a verified copy of a separate existing assistant installation. Test and adapt it on your computer before describing it as a completed deployment.

## Features
- Speech-to-text using faster-whisper
- Local language-model responses through Ollama
- Text-to-speech using system voices through pyttsx3
- Configurable wake phrase (checked after a manually started recording; not always-on)
- Local-first setup with no cloud API key required by default
- No arbitrary terminal command execution

## Architecture
```text
Microphone → Audio capture → Whisper transcription
                                  ↓
                           Wake phrase check
                                  ↓
                       Ollama local model API
                                  ↓
                          Text-to-speech
                                  ↓
                                Speaker
```

## Requirements
- Windows 10/11
- Python 3.10–3.12 recommended
- Ollama and a locally downloaded model
- Microphone and speakers

## Quick start (PowerShell)
```powershell
git clone https://github.com/Mickey-04/Scoby.git
cd Scoby
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
ollama pull dolphin3
Copy-Item config\config.example.json config\config.json
python -m scoby
```
Start Ollama before running Scoby. If your installed model uses a different tag, update `ollama_model` in `config/config.json`.

## Repository guide
- `scoby/` — application modules
- `config/config.example.json` — safe sample configuration
- `docs/INSTALLATION.md` — setup and troubleshooting
- `docs/ARCHITECTURE.md` — components and data flow
- `docs/PROJECT_REPORT.md` — project report and future scope
- `tests/README.md` — suggested tests

## Privacy and security
Do not commit `.env`, `config/config.json`, credentials, tokens, audio recordings, model weights, or logs. The root `.gitignore` excludes these local files. The default application connects to Ollama on localhost and does not execute shell commands.

## Limitations
Wake phrase detection is transcription-based after a short manual recording. There is no continuous wake-word listener, persistent conversation memory, GUI, or desktop automation in this starter. Performance depends on CPU, RAM, microphone, and model size.

## License
MIT — see [LICENSE](LICENSE).
