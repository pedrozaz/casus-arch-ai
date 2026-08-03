import subprocess
from typing import Any

from casus.tools.base import BaseTool


class AudioControlTool(BaseTool):
    name = "audio_control"
    description = (
        "Controla o volume e estado de áudio do Arch Linux. "
        "Permite aumentar, diminuir, silenciar e desmutar o volume do sistema. "
    )
    parameters = {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["set", "increase", "decrease", "mute", "unmute", "status"],
                "description": "Ação de áudio a ser executada.",
            },
            "value": {
                "type": "integer",
                "description": "Valor em porcentagem para ajustar o volume (ex: 10, 50, 100).",
            },
        },
        "required": ["action"],
    }

    def execute(self, action: str, value: int | None = None, **kwargs: Any) -> str:
        try:
            if action == "set" and value is not None:
                subprocess.run(
                    ["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"{value}%"],
                    check=True,
                )
                return f"Volume ajustado para {value}%."

            elif action == "increase":
                step = value or 10
                subprocess.run(
                    ["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"+{step}%"],
                    check=True,
                )
                return f"Volume aumentado em {step}%."

            elif action == "decrease":
                step = value or 10
                subprocess.run(
                    ["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"-{step}%"],
                    check=True,
                )
                return f"Volume diminuído em {step}%."

            elif action == "mute":
                subprocess.run(
                    ["pactl", "set-sink-mute", "@DEFAULT_SINK@", "1"],
                    check=True,
                )
                return "Áudio silenciado."

            elif action == "unmute":
                subprocess.run(
                    ["pactl", "set-sink-mute", "@DEFAULT_SINK@", "0"],
                    check=True,
                )
                return "Áudio desmutado."

            elif action == "status":
                result = subprocess.run(
                    ["pactl", "get-sink-volume", "@DEFAULT_SINK@"],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                volume_info = result.stdout.strip()
                return f"Status do áudio: {volume_info}"

            return "Ação inválida."
        except Exception as e:
            return f"Erro ao controlar áudio: {e}"
