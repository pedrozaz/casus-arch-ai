"""
Ferramenta de informações de rede no Arch Linux.
"""

import socket
import subprocess
from typing import Any

from casus.tools.base import BaseTool


class NetworkInfoTool(BaseTool):
    name = "get_network_info"
    description = "Obtém o endereço IP, nome de hostname e interfaces de rede ativas no sistema."
    parameters = {
        "type": "object",
        "properties": {},
    }

    def execute(self, **kwargs: Any) -> str:
        results = []
        try:
            hostname = socket.gethostname()
            results.append(f"Nome do hostname: {hostname}")

            out = subprocess.check_output(["ip", "-brief", "address", "show"], text=True).strip()
            results.append(f"Interfaces de rede ativas:\n{out}")

        except Exception as e:
            results.append(f"Erro ao obter informações de rede: {str(e)}")

        return "\n".join(results)
