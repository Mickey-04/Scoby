# SCOBY — Project Report

## 1. Introduction
SCOBY is a personal desktop voice-assistant starter project designed to demonstrate how speech recognition, local language-model inference, and speech synthesis can be connected in a Python application.

## 2. Problem Statement
Many voice-assistant solutions depend on hosted services, network access, or third-party API credentials. This project explores a local-first workflow in which speech recognition and language generation can run on the user's computer, reducing the need to send conversational content to a cloud AI provider.

## 3. Objectives
- Accept voice input through a microphone.
- Convert speech into text.
- Activate the assistant when a configurable wake phrase is present.
- Generate a response using a locally hosted language model.
- Read the response aloud.
- Keep configuration and credentials out of the public repository.

## 4. Technology Stack
| Technology | Purpose |
|---|---|
| Python | Main application language |
| faster-whisper | Speech-to-text |
| Ollama | Local model runtime and HTTP interface |
| Dolphin 3 (configurable) | Example local language model |
| pyttsx3 | Text-to-speech using system voices |
| sounddevice / NumPy | Microphone audio capture |

## 5. System Workflow
The user starts a short recording window. Whisper transcribes the captured audio. The application checks whether the configured wake phrase appears. If it does, the remaining text is passed to Ollama. The generated response is displayed and optionally spoken through the system voice engine.

## 6. Security and Privacy
The default setup uses a local Ollama endpoint and does not require a cloud API key. The project includes a `.gitignore` that excludes local configuration, environment files, credentials, audio recordings, model files, and logs. The assistant does not execute terminal commands. Users should still review changes before publishing and avoid exposing local services to untrusted networks.

## 7. Current Limitations
This is a starter implementation rather than a production-grade always-on assistant. Wake phrase detection is based on transcription in manually triggered recording windows. Response speed depends on the computer's CPU, available memory, Whisper model size, and Ollama model. The current implementation does not provide persistent conversation memory, a graphical interface, or arbitrary desktop automation.

## 8. Future Scope
- Add a dedicated wake-word engine.
- Add configurable male/female voice selection and optional Piper TTS.
- Add safe, allow-listed desktop actions with explicit user approval.
- Add conversation history with user-controlled local storage.
- Add a graphical user interface and system-tray controls.
- Add automated tests and structured logging.

## 9. Conclusion
SCOBY demonstrates an extensible local voice-assistant architecture using widely available Python tools. Its modular structure makes it suitable for learning, experimentation, and further development in speech processing and local AI systems.

## 10. Reproducibility Note
This repository is a clean reference implementation authored independently for publication. It is not a verified export of a separate pre-existing assistant installation. Test the setup on the target computer and update the report with actual screenshots and measured performance before presenting it as a completed deployment.
