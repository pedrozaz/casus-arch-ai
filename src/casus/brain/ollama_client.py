from collections.abc import Generator
from typing import Any, cast

import requests

from casus.tools.base import BaseTool


class OllamaClient:
    def __init__(
        self,
        model_name: str = "qwen2.5:14b",
        host: str = "http://localhost:11434",
        keep_alive: str = "30m",
    ):
        self.model_name = model_name
        self.host = host
        self.keep_alive = keep_alive
        self.api_url = f"{host}/api/chat"

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[BaseTool] | None = None,
    ) -> dict[str, Any]:
        """Faz uma chamada síncrona sem streaming ao Ollama."""
        payload: dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            "stream": False,
            "keep_alive": self.keep_alive,
        }

        if tools:
            payload["tools"] = [tool.to_ollama_schema() for tool in tools]

        response = requests.post(self.api_url, json=payload, timeout=180)
        response.raise_for_status()
        data = response.json()
        return cast(dict[str, Any], data["message"])

    def chat_stream(
        self,
        messages: list[dict[str, Any]],
        tools: list[BaseTool] | None = None,
    ) -> Generator[tuple[str, dict[str, Any] | None], None, None]:
        """Faz streaming da resposta token a token.

        Yields (chunk_text, final_tool_calls_dict)
        """
        payload: dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            "stream": True,
            "keep_alive": self.keep_alive,
        }

        if tools:
            payload["tools"] = [tool.to_ollama_schema() for tool in tools]

        with requests.post(self.api_url, json=payload, stream=True, timeout=180) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line:
                    import json

                    chunk = json.loads(line.decode("utf-8"))
                    msg = chunk.get("message", {})
                    content = msg.get("content", "")
                    yield content, msg
