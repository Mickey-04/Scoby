import requests

class LocalLLM:
    def __init__(self, base_url: str, model: str, system_prompt: str):
        self.url = base_url.rstrip("/") + "/api/chat"
        self.model = model
        self.system_prompt = system_prompt

    def ask(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "stream": False,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": prompt}
            ]
        }
        response = requests.post(self.url, json=payload, timeout=180)
        response.raise_for_status()
        data = response.json()
        return data.get("message", {}).get("content", "").strip() or "I couldn't generate a response."
