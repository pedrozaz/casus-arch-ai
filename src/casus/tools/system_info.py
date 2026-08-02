import subprocess
from typing import Any

from casus.tools.base import BaseTool


class SystemInfoTool(BaseTool):
    name = "get_system_info"
    description = (
        "Obtém informações atualizadas do sistema, uso de memória RAM, CPU e status da GPU NVIDIA."
    )
    parameters = {
        "type": "object",
        "properties": {
            "target": {
                "type": "string",
                "enum": ["all", "gpu", "memory"],
                "description": "Qual componente consultar: 'gpu', 'memory' ou 'all' para todos.",
            }
        },
        "required": ["target"],
    }

    def execute(self, target: str = "all", **kwargs: Any) -> str:
        results = []

        if target in ("gpu", "all"):
            try:
                out = subprocess.check_output(
                    [
                        "nvidia-smi",
                        "--query-gpu=name,temperature.gpu,memory.used,memory.total,utilization.gpu",
                        "--format=csv,noheader,nounits",
                    ],
                    text=True,
                ).strip()
                name, temp, mem_used, mem_total, util = out.split(", ")
                gpu_msg = (
                    f"GPU: {name} | Temp: {temp}°C | "
                    f"VRAM: {mem_used}MB / {mem_total}MB | Uso: {util}%"
                )
                results.append(gpu_msg)
            except Exception as e:
                results.append(f"Erro ao consultar GPU: {e}")

        if target in ("memory", "all"):
            try:
                out = subprocess.check_output(["free", "-h"], text=True).strip()
                results.append(f"Memória:\n{out}")
            except Exception as e:
                results.append(f"Erro ao consultar Memória: {e}")

        return "\n".join(results)
