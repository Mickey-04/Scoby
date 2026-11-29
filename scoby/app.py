from .config import load_config
from .audio import record_audio
from .speech import SpeechRecognizer
from .llm import LocalLLM
from .voice import Speaker

def main():
    cfg = load_config()
    name = cfg["assistant_name"]
    recognizer = SpeechRecognizer(
        cfg.get("whisper_model", "base"),
        cfg.get("whisper_device", "cpu"),
        cfg.get("whisper_compute_type", "int8")
    )
    llm = LocalLLM(cfg["ollama_url"], cfg["ollama_model"],
                   cfg.get("system_prompt", f"You are {name}, a helpful assistant."))
    speaker = Speaker() if cfg.get("speak_responses", True) else None

    print(f"\n{name} is ready. Say '{cfg['wake_phrase']}' in a recording to activate.")
    print("Press Ctrl+C to quit. This starter listens in short, manual recording windows.")
    try:
        while True:
            input("\nPress Enter to record (or Ctrl+C to exit)...")
            audio = record_audio(int(cfg.get("record_seconds", 5)),
                                 int(cfg.get("sample_rate", 16000)))
            text = recognizer.transcribe(audio)
            if not text:
                print("No speech detected.")
                continue
            print(f"You: {text}")
            wake = cfg["wake_phrase"].lower()
            if wake not in text.lower():
                print(f"Wake phrase not detected. Start your next recording with '{wake}'.")
                continue
            prompt = text.lower().replace(wake, "", 1).strip(" ,.!?")
            if not prompt:
                prompt = "Hello! Are you there?"
            try:
                answer = llm.ask(prompt)
            except Exception as exc:
                print(f"Local model error: {exc}")
                print("Check that Ollama is running and the configured model is installed.")
                continue
            print(f"{name}: {answer}")
            if speaker:
                speaker.say(answer)
    except KeyboardInterrupt:
        print(f"\n{name} shutting down. Goodbye!")
