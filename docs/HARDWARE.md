# Requisitos de Hardware do Casus

## Hardware de Referência (Testado)

| Componente | Especificação |
| :--- | :--- |
| **CPU** | AMD Ryzen 5 4500 (6 cores / 12 threads) |
| **RAM** | 16 GB DDR4 |
| **GPU** | NVIDIA GeForce RTX 5060 Ti (16 GB VRAM) |
| **OS** | Arch Linux (kernel 6.x) |
| **Audio** | PipeWire + WirePlumber |

## Consumo de Recursos

| Componente | VRAM | RAM | Processador |
| :--- | :--- | :--- | :--- |
| Qwen 2.5:14B (Ollama CUDA) | ~10 GB | ~1 GB | GPU |
| Faster-Whisper large-v3-turbo | ~1.5 GB | ~300 MB | GPU |
| Kokoro-TTS v1.0 (ONNX) | 0 | ~500 MB | CPU |
| **Total em uso simultâneo** | **~11.5 GB** | **~1.8 GB** | GPU + 1 core CPU |

## Alternativas para Máquinas Mais Fracas

### GPU com 8 GB de VRAM

| Componente | Alternativa |
| :--- | :--- |
| **LLM** | `qwen2.5:7b` (~4.5 GB VRAM) em vez de `14b` |
| **STT** | `large-v3-turbo` continua cabendo (~1.5 GB) |
| **TTS** | Kokoro-TTS já roda na CPU, sem impacto |

Altere o modelo no `main.py`:
```python
client = OllamaClient(model_name="qwen2.5:7b")
```

### GPU com 4 GB de VRAM (ou sem GPU dedicada)

| Componente | Alternativa |
| :--- | :--- |
| **LLM** | `qwen2.5:3b` (~2 GB VRAM) ou `qwen2.5:1.5b` (~1 GB) |
| **STT** | `base` ou `small` em vez de `large-v3-turbo` |
| **TTS** | Trocar Kokoro por Piper-TTS (mais leve) |

Altere o transcritor no `main.py`:
```python
transcriber = Transcriber(model_size="base")
```

Altere o speaker para Piper:
```python
speaker = Speaker(engine="piper")
```

### Sem GPU (CPU Only)

| Componente | Alternativa |
| :--- | :--- |
| **LLM** | `qwen2.5:1.5b` via `ollama` (pacote base, sem CUDA) |
| **STT** | `Transcriber(model_size="tiny", device="cpu", compute_type="int8")` |
| **TTS** | `Speaker(engine="piper")` |

Instale o pacote base do Ollama:
```bash
sudo pacman -S ollama
```

## Benchmarks de Referência (RTX 5060 Ti 16 GB)

| Métrica | Valor |
| :--- | :--- |
| Tokens/s (Qwen 2.5:14B) | ~50-60 t/s |
| Latência STT (frase de 3s) | ~200-400 ms |
| Latência TTS (frase curta) | ~300-500 ms |
| Tempo de cold-start do modelo | ~4s (eliminado com `keep_alive=30m`) |
