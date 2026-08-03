"""
Casus - Assistente de voz/texto 100% local para Arch Linux.

Copyright (c) 2026 Guilherme Pedroza. All Rights Reserved.
Licenciado sob a licença MIT. Consulte o arquivo LICENSE para obter detalhes.

DISCLAIMER: Esta é uma ferramenta open-source independente para automação e
assistência de usuário no Arch Linux. Não é afiliada a nenhuma empresa ou organização.
Use por sua conta e risco.
"""

import sys

from casus.brain.agent import Agent
from casus.brain.ollama_client import OllamaClient
from casus.tools.registry import ToolRegistry

CLI_BANNER = """
======================================================================================
        Casus-Arch-AI - v0.1.0 (TERMINAL CLI)
        Copyright (c) 2026 Guilherme Pedroza. Licensed under the MIT License.
        Local assistant for Arch Linux automation and system control.
======================================================================================
Digite 'sair' ou 'exit' para encerrar a sessão.
--------------------------------------------------------------------------------------
"""


def main() -> None:
    print(CLI_BANNER)

    client = OllamaClient(model_name="qwen2.5:14b")

    registry = ToolRegistry()
    registry.discover_tools()
    tools = registry.get_all_tools()

    print(f"[i] Ferramentas carregadas: {[tool.name for tool in tools]}\n")

    agent = Agent(ollama_client=client, tools=tools)

    while True:
        try:
            user_input = input("Você > ").strip()
            if not user_input:
                continue

            if user_input.lower() in {"sair", "exit", "quit"}:
                print("Até logo, chefe!")
                break

            print("\nCasus > ", end="", flush=True)

            def print_token(token: str) -> None:
                sys.stdout.write(token)
                sys.stdout.flush()

            agent.run_stream(user_input, on_token=print_token)
            print("\n")

        except KeyboardInterrupt:
            print("\nEncerrando o programa. Até logo, chefe!")
            sys.exit(0)
        except Exception as e:
            print(f"\n[x] Erro: {e}\n")


if __name__ == "__main__":
    main()
