import shutil
import subprocess
from typing import Any

from casus.tools.base import BaseTool


class AppLauncherTool(BaseTool):
    name = "launch_app"
    description = (
        "Abre um aplicativo ou programa instalado no Arch Linux. "
        "Exemplos de apps: 'alacritty', 'firefox', 'code', 'spotify'."
    )
    parameters = {
        "type": "object",
        "properties": {
            "app_name": {
                "type": "string",
                "description": "Nome do executável ou programa a ser aberto.",
            }
        },
        "required": ["app_name"],
    }

    def execute(self, app_name: str, **kwargs: Any) -> str:
        clean_name = app_name.lower().strip()
        binary = shutil.which(clean_name)

        if not binary:
            return f"Erro: O aplicativo '{clean_name}' não foi encontrado no sistema."

        try:
            subprocess.Popen(
                [binary],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            return f"Aplicativo '{app_name}' iniciado com sucesso."
        except Exception as e:
            return f"Erro ao iniciar o aplicativo '{app_name}': {str(e)}"
