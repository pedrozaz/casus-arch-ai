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
from casus.stt.listener import AudioListener
from casus.stt.transcriber import Transcriber
from casus.tools.registry import ToolRegistry
from casus.tts.speaker import Speaker

CLI_BANNER = """
======================================================================================
        Casus-Arch-AI - v0.3.0-dev (TERMINAL CLI + SÍNTESE DE VOZ)
        Copyright (c) 2026 Guilherme Pedroza. Licensed under the MIT License.
        Local assistant for Arch Linux automation and system control.
======================================================================================
Digite 'modo' para alternar entre os modos de entrada de texto e voz.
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

    transcriber = Transcriber(model_size="large-v3-turbo")
    listener = AudioListener()
    speaker = Speaker()

    input_mode = "text"
    print(f"\n [i] Modo inicial: [{input_mode.upper()}]. Digite 'modo' para alternar.\n")

    while True:
        try:
            user_input = ""

            if input_mode == "text":
                raw_input = input("Você (texto) > ").strip()
                if not raw_input:
                    continue

                if raw_input.lower() == "modo":
                    input_mode = "voice"
                    print("\n [i] Modo alterado para: [VOZ]\n")
                    continue

                if raw_input.lower() in ["sair", "exit", "quit"]:
                    print("\nEncerrando a sessão. Até logo, chefe!")
                    break

                user_input = raw_input

            else:
                cmd = input("Pressione ENTER para falar (ou digite 'modo'/'sair'): ").strip()
                if cmd.lower() == "modo":
                    input_mode = "text"
                    print("\n [i] Modo alterado para: [TEXTO]\n")
                    continue
                if cmd.lower() in ["sair", "exit", "quit"]:
                    print("\nEncerrando a sessão. Até logo, chefe!")
                    break

                audio_data = listener.listen_phrase()
                if audio_data.size == 0:
                    print("[!] Nenhuma fala detectada. Tente novamente.")
                    continue

                user_input = transcriber.transcribe(audio_data)
                print(f' Transcrição: "{user_input}"')

            if not user_input:
                continue

            print("\nCasus > ", end="", flush=True)

            def print_token(token: str) -> None:
                sys.stdout.write(token)
                sys.stdout.flush()

            response = agent.run_stream(user_input, on_token=print_token)
            print("\n")

            if response:
                speaker.speak(response)

        except KeyboardInterrupt:
            print("\n[!] Interrompido pelo usuário. Encerrando a sessão.")
            break
        except Exception as e:
            print(f"[!] Erro: {e}\n")


if __name__ == "__main__":
    main()
