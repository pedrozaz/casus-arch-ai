import numpy as np


class EnergyVAD:
    def __init__(self, threshold: float = 0.015):
        self.threshold = threshold

    def is_speech(self, audio_chunk: np.ndarray) -> bool:
        if audio_chunk.size == 0:
            return False
        rms = np.sqrt(np.mean(np.square(audio_chunk)))
        return bool(rms > self.threshold)
