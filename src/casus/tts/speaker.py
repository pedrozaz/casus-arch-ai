import io
import os
import urllib.request
import wave

import numpy as np
import piper
import sounddevice as sd

VOICE_DIR = os.path.expanduser("~/.cache/casus/voices")
DEFAULT_VOICE = "pt_BR-faber-medium"
HF_BASE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/faber/medium/"


class Speaker:
    def __init__(self, voice_name: str = DEFAULT_VOICE):
        self.voice_name = voice_name
        self.onnx_path = os.path.join(VOICE_DIR, f"{voice_name}.onnx")
        self.json_path = os.path.join(VOICE_DIR, f"{voice_name}.onnx.json")

        self._ensure_voice_downloaded()
        print(f"🗣️ Inicializando síntese de voz ({voice_name})...")
        self.voice = piper.PiperVoice.load(self.onnx_path, self.json_path)

    def _ensure_voice_downloaded(self) -> None:
        """Garante que os arquivos do modelo ONNX e JSON estão baixados localmente."""
        os.makedirs(VOICE_DIR, exist_ok=True)

        if not os.path.exists(self.onnx_path):
            print(f"📥 Baixando modelo de voz PT-BR ({self.voice_name}.onnx)...")
            urllib.request.urlretrieve(f"{HF_BASE_URL}{self.voice_name}.onnx", self.onnx_path)

        if not os.path.exists(self.json_path):
            print(f"📥 Baixando configuração da voz ({self.voice_name}.onnx.json)...")
            urllib.request.urlretrieve(f"{HF_BASE_URL}{self.voice_name}.onnx.json", self.json_path)

    def speak(self, text: str) -> None:
        clean_text = text.strip()
        if not clean_text:
            return

        try:
            audio_stream = io.BytesIO()
            with wave.open(audio_stream, "wb") as wav_file:
                self.voice.synthesize_wav(clean_text, wav_file)

            audio_stream.seek(0)
            with wave.open(audio_stream, "rb") as wav_file:
                sample_rate = wav_file.getframerate()
                frames = wav_file.readframes(wav_file.getnframes())
                audio_data = np.frombuffer(frames, dtype=np.int16)

            sd.play(audio_data, samplerate=sample_rate)
            sd.wait()
        except Exception as e:
            print(f"[!] Erro na síntese de voz: {e}")
