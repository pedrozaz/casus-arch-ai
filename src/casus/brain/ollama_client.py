from typing import Any, cast

import requests

from casus.tools.base import BaseTool


class OllamaClient:
    def __init__(self, model_name: str = "qwen2.5:14b", host: str = "http://localhost:11434"):
        self.model_name = model_name
        self.host = host
        self.api_url = f"{host}/api/chat"

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[BaseTool] | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            "stream": False,
        }

        if tools:
            payload["tools"] = [tool.to_ollama_schema() for tool in tools]

        response = requests.post(self.api_url, json=payload, timeout=180)
        response.raise_for_status()
        data = response.json()
        return cast(dict[str, Any], data["message"])
