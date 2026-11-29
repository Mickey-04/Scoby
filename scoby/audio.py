import numpy as np
import sounddevice as sd

def record_audio(seconds: int, sample_rate: int = 16000):
    print(f"Listening for {seconds} seconds...")
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate,
                   channels=1, dtype="float32")
    sd.wait()
    return np.squeeze(audio)
