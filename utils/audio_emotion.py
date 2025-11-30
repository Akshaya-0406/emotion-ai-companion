import librosa
import numpy as np


class AudioEmotion:
    def __init__(self):
        # No heavy models, just feature-based rules
        pass

    def predict_from_file(self, file_path: str):
        # Load audio (librosa can read wav/mp3 if ffmpeg/audioread is available)
        y, sr = librosa.load(file_path, sr=None, mono=True)

        # Root Mean Square energy (loudness)
        rms = librosa.feature.rms(y=y).mean()

        # Tempo estimation
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)

        # Simple rule-based classification
        if rms < 0.02:
            emotion = "calm"
        elif rms > 0.06 and tempo > 120:
            emotion = "angry"
        elif tempo < 80:
            emotion = "sad"
        else:
            emotion = "happy"

        return {
            "label": emotion,
            "rms": float(rms),
            "tempo": float(tempo),
        }
