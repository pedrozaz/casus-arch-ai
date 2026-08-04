"""Módulo de síntese de voz para o Casus."""

import io
import os
import urllib.request
import wave

import numpy as np
import sounddevice as sd

CACHE_DIR = os.path.expanduser("~/.cache/casus/voices")
KOKORO_MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx"
KOKORO_VOICES_URL = (
    "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin"
)
PIPER_HF_BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/edresson/low/"


class Speaker:
    """Sintetizador de voz offline configurável (Kokoro-TTS ou Piper-TTS)."""

    def __init__(
        self,
        engine: str = "kokoro",
        voice_a: str = "pm_alex",
        voice_b: str | None = "pm_santa",
        blend_weight: float = 0.4,
    ):
        self.engine = engine.lower()
        os.makedirs(CACHE_DIR, exist_ok=True)

        if self.engine == "kokoro":
            from kokoro_onnx import Kokoro

            model_path = os.path.join(CACHE_DIR, "kokoro-v1.0.onnx")
            voices_path = os.path.join(CACHE_DIR, "voices-v1.0.bin")

            if not os.path.exists(model_path):
                print("📥 Baixando modelo Kokoro-TTS v1.0...")
                urllib.request.urlretrieve(KOKORO_MODEL_URL, model_path)
            if not os.path.exists(voices_path):
                print("📥 Baixando arquivo de vozes do Kokoro...")
                urllib.request.urlretrieve(KOKORO_VOICES_URL, voices_path)

            self._kokoro = Kokoro(model_path, voices_path)

            if voice_b:
                msg = (
                    f"🗣️ Mesclando vozes Kokoro: {voice_a} ({blend_weight * 100:.0f}%) "
                    f"+ {voice_b} ({(1 - blend_weight) * 100:.0f}%)..."
                )
                print(msg)
                style_a = self._kokoro.get_voice_style(voice_a)
                style_b = self._kokoro.get_voice_style(voice_b)
                self.voice = blend_weight * style_a + (1.0 - blend_weight) * style_b
            else:
                print(f"🗣️ Inicializando Kokoro-TTS ({voice_a})...")
                self.voice = voice_a

        elif self.engine == "piper":
            import piper

            piper_name = "pt_BR-edresson-low"
            onnx_path = os.path.join(CACHE_DIR, f"{piper_name}.onnx")
            json_path = os.path.join(CACHE_DIR, f"{piper_name}.onnx.json")

            if not os.path.exists(onnx_path):
                print(f"📥 Baixando modelo Piper ({piper_name}.onnx)...")
                urllib.request.urlretrieve(f"{PIPER_HF_BASE}{piper_name}.onnx", onnx_path)
            if not os.path.exists(json_path):
                print(f"📥 Baixando configuração Piper ({piper_name}.onnx.json)...")
                urllib.request.urlretrieve(f"{PIPER_HF_BASE}{piper_name}.onnx.json", json_path)

            print(f"🗣️ Inicializando Piper-TTS ({piper_name})...")
            self._piper_voice = piper.PiperVoice.load(onnx_path, json_path)

    def speak(self, text: str) -> None:
        """Sintetiza o texto e reproduz via PipeWire/SoundDevice."""
        clean_text = text.strip()
        if not clean_text:
            return

        try:
            if self.engine == "kokoro":
                samples, sample_rate = self._kokoro.create(
                    clean_text, voice=self.voice, lang="pt-br"
                )
                sd.play(samples, samplerate=sample_rate)
                sd.wait()

            elif self.engine == "piper":
                audio_stream = io.BytesIO()
                with wave.open(audio_stream, "wb") as wav_file:
                    self._piper_voice.synthesize_wav(clean_text, wav_file)

                audio_stream.seek(0)
                with wave.open(audio_stream, "rb") as wav_file:
                    sample_rate = wav_file.getframerate()
                    frames = wav_file.readframes(wav_file.getnframes())
                    audio_data = np.frombuffer(frames, dtype=np.int16)

                sd.play(audio_data, samplerate=sample_rate)
                sd.wait()

        except Exception as e:
            print(f"[!] Erro na síntese de voz: {e}")
