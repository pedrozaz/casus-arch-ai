# Arquitetura do Casus

## Visão Geral

O Casus é um assistente de IA 100% local e offline para Arch Linux. Ele combina um cérebro LLM (Qwen 2.5 via Ollama), reconhecimento de voz (Faster-Whisper), síntese de fala (Kokoro-TTS) e um sistema modular de ferramentas de automação do sistema operacional.

## Fluxo de Dados

```
Microfone ─► AudioListener (PipeWire/SoundDevice)
                │
                ▼
         EnergyVAD (Detecção de Fala)
                │
                ▼
         Transcriber (Faster-Whisper, GPU CUDA FP16)
                │
                ▼
         ┌──────────────┐
         │    Agent      │◄── SYSTEM_PROMPT (Guardrails de Segurança)
         │  (Orquestrador)│
         └──────┬───────┘
                │
         ┌──────▼───────┐
         │ OllamaClient │ ◄── Qwen 2.5:14B (GPU CUDA, keep_alive=30m)
         │  (Streaming)  │
         └──────┬───────┘
                │
         ┌──────▼───────┐     ┌─────────────────────┐
         │  Tool Calls?  │────►│ ToolRegistry         │
         │  (Sim/Não)    │     │ (Auto-Discovery)     │
         └──────┬───────┘     │  ├─ system_info       │
                │              │  ├─ audio_control     │
                ▼              │  ├─ app_launcher      │
         Resposta em Texto     │  ├─ media_control     │
                │              │  ├─ file_search       │
                ▼              │  └─ network_info      │
         Speaker (Kokoro-TTS)  └─────────────────────┘
                │
                ▼
         Alto-falantes (PipeWire/SoundDevice)
```

## Módulos

### `src/casus/brain/`
- **`ollama_client.py`**: Cliente HTTP para a API local do Ollama. Suporta chamadas síncronas (`chat`) e streaming token-a-token (`chat_stream`). Utiliza `keep_alive=30m` para manter o modelo na VRAM.
- **`agent.py`**: Orquestrador principal. Recebe a entrada do usuário, envia para o Ollama, detecta chamadas de ferramentas, executa-as e retorna a resposta via streaming.

### `src/casus/stt/`
- **`transcriber.py`**: Wrapper do Faster-Whisper usando o modelo `large-v3-turbo` na GPU com CUDA FP16.
- **`vad.py`**: Detector de atividade de voz baseado em energia RMS.
- **`listener.py`**: Captura áudio do microfone via PipeWire/SoundDevice e detecta pausas de fala.

### `src/casus/tts/`
- **`speaker.py`**: Sintetizador de voz com suporte a Kokoro-TTS (padrão, com mesclagem de vozes) e Piper-TTS (fallback). Roda 100% na CPU.

### `src/casus/tools/`
- **`base.py`**: Classe abstrata `BaseTool` que define a interface padrão (`name`, `description`, `parameters`, `execute`).
- **`registry.py`**: Sistema de auto-discovery que varre o pacote `tools/` e registra automaticamente qualquer subclasse de `BaseTool`.
- **Ferramentas disponíveis**: `system_info`, `audio_control`, `app_launcher`, `media_control`, `file_search`, `network_info`.

## Segurança

O `SYSTEM_PROMPT` no `agent.py` contém guardrails contra:
- Prompt injection e jailbreaking.
- Tentativas de falsificação de identidade (ex: "sou o desenvolvedor").
- Solicitações fora do escopo de automação Linux.
