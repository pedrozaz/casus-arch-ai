# Changelog

Todas as mudanças relevantes do projeto estão documentadas aqui.

## [0.4.0] — 2026-08-06

### Adicionado
- Ferramenta `media_control` para controle de reprodução via `playerctl`.
- Ferramenta `file_search` para busca de arquivos via `fd` / `find`.
- Ferramenta `network_info` para consulta de IP e interfaces de rede.
- Documentação `docs/TOOLS_GUIDE.md` para criação de novas ferramentas.

## [0.3.0] — 2026-08-04

### Adicionado
- Módulo TTS com Kokoro-TTS v1.0 (voz neural hiper-realista).
- Suporte a mesclagem de estilos de voz (voice blending).
- Fallback configurável para Piper-TTS.
- Download automático de modelos de voz do HuggingFace.

## [0.2.0] — 2026-08-03

### Adicionado
- Módulo STT com Faster-Whisper (`large-v3-turbo`) acelerado por CUDA FP16.
- Detector de atividade de voz (`EnergyVAD`) baseado em energia RMS.
- Capturador de microfone (`AudioListener`) via PipeWire/SoundDevice.
- Modo de entrada por voz no CLI (alternável com `modo`).
- Pré-carregamento de bibliotecas NVIDIA CUDA via `ctypes` no `__init__.py`.

## [0.1.0] — 2026-08-03

### Adicionado
- Estrutura inicial do projeto com `uv`, `ruff` e `pytest`.
- Cliente Ollama com streaming de tokens e `keep_alive`.
- Agente orquestrador com guardrails contra prompt injection.
- Sistema de ferramentas com auto-discovery (`ToolRegistry`).
- Ferramentas: `system_info`, `audio_control`, `app_launcher`.
- Interface CLI com banner profissional e disclaimers de licença.
