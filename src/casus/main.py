import sys

from casus.brain.agent import Agent
from casus.brain.ollama_client import OllamaClient
from casus.tools.registry import ToolRegistry


def main() -> None:
    print("Casus-Arch-AI v0.1.0 (Terminal)")
    print("Digite 'sair' ou 'exit' para encerrar o programa.\n")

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
