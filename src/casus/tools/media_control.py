"""
Ferramenta de controle de mídia via MPRIS / playerctl no Arch Linux.
"""

import subprocess
from typing import Any

from casus.tools.base import BaseTool


class MediaControlTool(BaseTool):
    name = "media_control"
    description = (
        "Controla a reprodução de mídia no sistema usando MPRIS / playerctl. "
        "Permite dar play, pause, avançar na faixa, voltar a faixa e "
        "consultar o status atual da reprodução. "
    )
    parameters = {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["play-pause", "next", "previous", "stop", "status"],
                "description": "A ação a ser executada no player de mídia.",
            }
        },
        "required": ["action"],
    }

    def execute(self, action: str, **kwargs: Any) -> str:
        try:
            if action in ("play-pause", "next", "previous", "stop"):
                subprocess.run(["playerctl", action], check=True)
                return f"Comando de mídia '{action}' executado com sucesso."

            elif action == "status":
                out = subprocess.check_output(
                    ["playerctl", "metadata", "--format", "{{ artist }} - {{ title }}"],
                    text=True,
                ).strip()
                return (
                    f"Tocando agora: {out}"
                    if out
                    else "Nenhuma mídia está sendo reproduzida no momento."
                )

            return "Ação de mídia inválida."
        except Exception as e:
            return f"Erro ao executar a ação de mídia (verifique o playerctl): {str(e)}"
