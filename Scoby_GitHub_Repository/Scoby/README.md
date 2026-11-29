# SCOBY — Personal Local AI Voice Assistant

SCOBY is a modular, privacy-conscious desktop voice-assistant starter project. It combines local speech recognition, a locally hosted language model through Ollama, and text-to-speech.

> **Important:** This is a clean reference implementation created independently. It is not a copy of your existing `D:\Minnie` project and has not been tested against your hardware. Configure and test each component locally.

## Highlights

- Speech-to-text with `faster-whisper`
- Local language-model responses through Ollama's localhost API
- Text-to-speech using `pyttsx3` (optional Piper integration can be added)
- Configurable wake phrase (simple transcription-based detection, not a dedicated always-on wake-word engine)
- Optional command approval gate; no arbitrary shell execution by default
- No cloud API key required for the default local setup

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

- Windows 10/11 (other OSes may work with dependency adjustments)
- Python 3.10–3.12 recommended
- Ollama installed and running locally
- A model pulled into Ollama (example below)
- Microphone and speakers

## Quick start (Windows PowerShell)

```powershell
git clone https://github.com/YOUR-USERNAME/scoby.git
cd scoby

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt

ollama pull dolphin3
ollama serve
```

In a second terminal:

```powershell
cd scoby
.\.venv\Scripts\Activate.ps1
Copy-Item config\config.example.json config\config.json
notepad config\config.json
python -m scoby
```

If your Ollama model has a different tag, change `ollama_model` in `config/config.json`.

## Configuration

`config/config.example.json` is safe to commit. Your personal `config/config.json` is ignored by Git. The default Ollama URL is `http://127.0.0.1:11434`; this is a local endpoint and does not require an API key.

## Privacy and security

- Do not commit `.env`, `config/config.json`, voice recordings, model files, tokens, passwords, or API keys.
- The default implementation calls only the local Ollama endpoint.
- No shell commands are executed by the assistant.
- Review code before enabling any future integrations.
- Keep Ollama bound to localhost unless you understand the network-security implications.

## Project status

Starter/reference implementation. Features may require tuning for your microphone, Windows audio drivers, model tag, and available RAM. A CPU-only laptop may respond slowly with larger models.

## Repository contents

See `docs/INSTALLATION.md`, `docs/ARCHITECTURE.md`, and `docs/PROJECT_REPORT.md`.

## License

MIT — see [LICENSE](LICENSE).
