import numpy as np
from faster_whisper import WhisperModel


class Transcriber:
    def __init__(
        self,
        model_size: str = "large-v3-turbo",
        device: str = "cuda",
        compute_type: str = "float16",
    ):
        print(f"👂 Carregando modelo Faster-Whisper ({model_size}) na GPU...")
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def transcribe(self, audio_data: np.ndarray, language: str = "pt") -> str:
        """Transcreve um array de áudio NumPy para texto."""
        if audio_data.size == 0:
            return ""

        segments, _ = self.model.transcribe(
            audio_data, language=language, beam_size=1, vad_filter=True
        )

        text_segments = [segment.text.strip() for segment in segments]
        return " ".join(text_segments).strip()
