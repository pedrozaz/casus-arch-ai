import time
from typing import Any

import numpy as np
import sounddevice as sd

from casus.stt.vad import EnergyVAD


class AudioListener:
    def __init__(self, sample_rate: int = 16000, silence_limit_sec: float = 1.2):
        self.sample_rate = sample_rate
        self.silence_limit_sec = silence_limit_sec
        self.vad = EnergyVAD()

    def listen_phrase(self) -> np.ndarray:
        print("\nEscutando... Fale agora no microfone!")
        audio_buffers: list[np.ndarray] = []
        is_speaking = False
        last_speech_time = time.time()

        def callback(indata: np.ndarray, frames: int, time_info: Any, status: Any) -> None:
            nonlocal is_speaking, last_speech_time
            chunk = indata.copy().flatten()

            if self.vad.is_speech(chunk):
                if not is_speaking:
                    is_speaking = True
                last_speech_time = time.time()
                audio_buffers.append(chunk)
            elif is_speaking:
                audio_buffers.append(chunk)

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            callback=callback,
            blocksize=int(self.sample_rate * 0.1),
        ):
            while True:
                time.sleep(0.05)
                if is_speaking and (time.time() - last_speech_time) > self.silence_limit_sec:
                    print("Pausa de fala detectada. Transcrevendo...")
                    break

        if audio_buffers:
            return np.concatenate(audio_buffers, axis=0)
        return np.array([], dtype=np.float32)
