#!/usr/bin/env bash
set -euo pipefail

echo "========================================"
echo "  Casus — Script de Instalação"
echo "  Arch Linux"
echo "========================================"
echo ""

check_cmd() {
    if ! command -v "$1" &>/dev/null; then
        echo "[!] $1 não encontrado. Instalando..."
        return 1
    else
        echo "[✓] $1 encontrado."
        return 0
    fi
}

echo "--- Verificando dependências do sistema ---"
echo ""

# uv
if ! check_cmd uv; then
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

# Ollama
if ! check_cmd ollama; then
    echo ""
    echo "Detectando GPU NVIDIA..."
    if command -v nvidia-smi &>/dev/null; then
        echo "[i] GPU NVIDIA detectada. Instalando ollama-cuda..."
        sudo pacman -S --noconfirm ollama-cuda
    else
        echo "[i] GPU NVIDIA não detectada. Instalando ollama (CPU)..."
        sudo pacman -S --noconfirm ollama
    fi
fi

# playerctl (opcional, para media_control)
if ! check_cmd playerctl; then
    sudo pacman -S --noconfirm playerctl
fi

# fd (opcional, para file_search)
if ! check_cmd fd; then
    sudo pacman -S --noconfirm fd
fi

# espeak-ng (dependência do Kokoro-TTS)
if ! check_cmd espeak-ng; then
    sudo pacman -S --noconfirm espeak-ng
fi

echo ""
echo "--- Iniciando o serviço do Ollama ---"
sudo systemctl enable --now ollama.service
echo "[✓] Serviço ollama ativo."

echo ""
echo "--- Baixando modelo LLM ---"
echo "[i] Baixando qwen2.5:14b (requer ~10 GB de VRAM)..."
echo "[i] Para máquinas com menos VRAM, use: ollama pull qwen2.5:7b"
ollama pull qwen2.5:14b

echo ""
echo "--- Instalando dependências Python ---"
uv sync --extra stt --extra tts --extra dev

echo ""
echo "========================================"
echo "  [✓] Instalação concluída!"
echo ""
echo "  Para iniciar o Casus:"
echo "    uv run python -m casus.main"
echo "========================================"
