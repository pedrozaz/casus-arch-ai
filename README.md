# 🕵️ Casus

Assistente de IA 100% local e offline para Arch Linux com entrada por voz e fala neural.

[![CI](https://github.com/pedroza/casus-arch-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroza/casus-arch-ai/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## O que é?

O Casus é um assistente pessoal que roda inteiramente na sua máquina, sem depender de nenhuma API externa ou serviço na nuvem. Ele escuta sua voz, entende suas solicitações, executa ações no sistema e responde com voz neural em Português.

**Stack:**
- **Cérebro**: Qwen 2.5:14B via Ollama (GPU CUDA)
- **Escuta**: Faster-Whisper large-v3-turbo (GPU CUDA FP16)
- **Fala**: Kokoro-TTS v1.0 com voice blending (CPU)
- **Ferramentas**: Auto-discovery de skills para automação do Arch Linux

## Requisitos

- Arch Linux com PipeWire
- NVIDIA GPU com ≥8 GB VRAM (ver [alternativas para hardware mais fraco](docs/HARDWARE.md))
- Python ≥3.11
- `uv`, `ollama-cuda`

## Instalação

```bash
git clone https://github.com/pedroza/casus-arch-ai.git
cd casus-arch-ai
chmod +x scripts/setup.sh
./scripts/setup.sh
```

## Uso

```bash
uv run python -m casus.main
```

### Comandos do CLI

| Comando | Ação |
| :--- | :--- |
| `modo` | Alterna entre entrada por texto e voz |
| `sair` / `exit` | Encerra a sessão |

### Exemplos de interação

- *"Como está minha GPU?"*
- *"Aumente o volume em 20%"*
- *"Abra o Firefox"*
- *"Procure o arquivo main.py"*
- *"Qual meu IP local?"*
- *"Qual música está tocando?"*

## Ferramentas Disponíveis

| Ferramenta | Descrição |
| :--- | :--- |
| `get_system_info` | Status de GPU, CPU e RAM |
| `audio_control` | Controle de volume via PipeWire/pactl |
| `launch_app` | Abertura de aplicativos |
| `media_control` | Controle de mídia via playerctl |
| `search_files` | Busca de arquivos via fd/find |
| `get_network_info` | IP local e interfaces de rede |

Para criar suas próprias ferramentas, consulte o [Guia de Ferramentas](docs/TOOLS_GUIDE.md).

## Documentação

- [Arquitetura](docs/ARCHITECTURE.md)
- [Requisitos de Hardware](docs/HARDWARE.md)
- [Guia de Ferramentas](docs/TOOLS_GUIDE.md)
- [Changelog](CHANGELOG.md)

## Licença

MIT — Copyright (c) 2026 Guilherme Pedroza.
