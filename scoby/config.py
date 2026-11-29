import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "config.json"
EXAMPLE_PATH = ROOT / "config" / "config.example.json"

def load_config():
    if not CONFIG_PATH.exists():
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        CONFIG_PATH.write_text(EXAMPLE_PATH.read_text(encoding="utf-8"), encoding="utf-8")
        print("Created config/config.json from example. Review it, then run Scoby again.")
        raise SystemExit(0)
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)
    required = ["assistant_name", "wake_phrase", "ollama_url", "ollama_model"]
    missing = [key for key in required if not config.get(key)]
    if missing:
        raise ValueError("Missing configuration values: " + ", ".join(missing))
    return config
