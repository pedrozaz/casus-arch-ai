"""
Ferramenta de busca de arquivos e diretórios no Arch Linux.
"""

import os
import subprocess
from typing import Any

from casus.tools.base import BaseTool


class FileSearchTool(BaseTool):
    name = "search_files"
    description = (
        "Busca arquivos ou diretórios por nome na pasta do usuário (~)."
        "Útil para encontrar PDFs, imagens, documentos e projetos."
    )
    parameters = {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Nome ou parte do nome do arquivo a ser buscado (ex: relatório, main.py).",
            },
            "folder": {
                "type": "string",
                "description": "Caminho da pasta onde a busca deve ser realizada. Se não for especificado, a busca será feita na pasta home (~).",
            },
        },
        "required": ["query"],
    }

    def execute(self, query: str, folder: str | None = None, **kwargs: Any) -> str:
        base_dir = os.path.expanduser("~")
        if folder:
            base_dir = os.path.expanduser(base_dir, folder)

        if not os.path.exists(base_dir):
            return f"Diretório '{base_dir}' não encontrado."

        try:
            cmd = ["fd", "--hidden", "--exclude", ".git", query, base_dir]

            try:
                out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()

            except Exception:
                cmd = ["find", base_dir, "--name", f"*{query}*", "-not", "-path", "*/.*"]
                out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()

            if not out:
                return f"Nenhum arquivo encontrado para a busca '{query}' em {base_dir}."

            lines = out.split("\n")[:10]  # limite de resutlados para evitar excesso de informação
            return f"Resultados encontrados ({len(lines)}:\n" + "\n".join(lines)

        except Exception as e:
            return f"Erro ao buscar arquivos: {str(e)}"
