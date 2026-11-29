# Installation Guide

## 1. Install prerequisites
1. Install Python 3.10–3.12.
2. Install Ollama from its official website.
3. Open PowerShell and run `ollama pull dolphin3`.
4. Confirm Ollama responds with `ollama list`.

## 2. Create the Python environment
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Configure
```powershell
Copy-Item config\config.example.json config\config.json
```
Edit `config/config.json`. Set `ollama_model` to the exact name shown by `ollama list`.

## 4. Run
```powershell
python -m scoby
```
The first Whisper run may download its model. Press Enter to record a short audio window. Include the wake phrase at the beginning of your request.

## Troubleshooting
- **Connection refused:** start Ollama (`ollama serve`) and retry.
- **Model not found:** run `ollama list` and use the exact model tag in config.
- **No microphone audio:** check Windows microphone privacy permissions and the default input device.
- **Slow transcription or replies:** use a smaller Whisper model and a smaller Ollama model; CPU-only inference can be slow.
- **TTS voice issue:** check Windows installed voices; `pyttsx3` uses system voices.

This version uses short, user-triggered recording windows. It is not a continuous always-listening daemon.
