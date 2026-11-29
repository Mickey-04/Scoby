from faster_whisper import WhisperModel

class SpeechRecognizer:
    def __init__(self, model_size="base", device="cpu", compute_type="int8"):
        print(f"Loading Whisper model: {model_size} ({device}/{compute_type})")
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def transcribe(self, audio):
        segments, _ = self.model.transcribe(audio, language="en", vad_filter=True)
        return " ".join(segment.text.strip() for segment in segments).strip()
