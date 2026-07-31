# Casus-Arch-AI

> **Casus** _(do curdo: Agente)_ - Assistente pessoal de voz 100% local, offline e de alta perfomance para Arch Linux.

[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](https://opensource.org/license/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Arch Linux](https://img.shields.io/badge/OS-Arch%20Linux-blueviolet.svg)](https://archlinux.org/)

---

## Sobre o projeto

O **Casus** é um agente de IA projetado para rodar inteiramente na sua máquina, sem dependência de nuvem, sem assinaturas e sem vazamento de dados.

Ele captura comandos de voz em Português do Brasil, interpreta a intenção através de modelos LLM open-source (Qwen 2.5) rodando na sua GPU e executa automações no sistema operacional.

## Stack Tecnológica

- **LLM Engine**: Ollama (Qwen 2.5 14B)
- **STT (Voz -> Texto)**: Faster-Whisper + Silero VAD
- **Audio System**: PipeWire + SoundDevice
- **Package Manager & Tooling**: `uv` + `ruff`

## Quickstart

```bash
# Clone o repositório
git clone https://github.com/pedrozaz/casus-arch-ai.git
cd casus-arch-ai

# Instale as dependências com uv
uv sync
```

## Licença

Distribuído sob a licença MIT. Veja LICENSE para mais informações.

---
