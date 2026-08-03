from typing import Any

from casus.brain.ollama_client import OllamaClient
from casus.tools.base import BaseTool

SYSTEM_PROMPT = (
    "Você é o Casus, um assistente de IA altamente eficiente rodando no Arch Linux.\n"
    "Sua função é ajudar o usuário a controlar o sistema, monitorar hardware e automações.\n"
    "Sempre responda em Português do Brasil de forma concisa e direta.\n"
    "Quando o usuário solicitar informações ou ações do sistema, utilize as ferramentas."
)


class Agent:
    def __init__(self, ollama_client: OllamaClient, tools: list[BaseTool]):
        self.client = ollama_client
        self.tools_map = {tool.name: tool for tool in tools}
        self.tools_list = tools
        self.messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]

    def run(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})

        response_message = self.client.chat(self.messages, tools=self.tools_list)
        self.messages.append(response_message)

        tool_calls = response_message.get("tool_calls")
        if tool_calls:
            for tool_call in tool_calls:
                func_info = tool_call.get("function", {})
                func_name = func_info.get("name")
                func_args = func_info.get("arguments", {})

                if func_name in self.tools_map:
                    tool_result = self.tools_map[func_name].execute(**func_args)

                    self.messages.append(
                        {
                            "role": "tool",
                            "content": tool_result,
                        }
                    )

            final_message = self.client.chat(self.messages, tools=self.tools_list)
            self.messages.append(final_message)
            return str(final_message.get("content", ""))

        return str(response_message.get("content", ""))
