import importlib
import pkgutil

from casus.tools.base import BaseTool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool | None:
        return self._tools.get(name)

    def get_all_tools(self) -> list[BaseTool]:
        return list(self._tools.values())

    def discover_tools(self) -> None:
        import casus.tools

        package = casus.tools
        prefix = package.__name__ + "."

        for _, module_name, _ in pkgutil.iter_modules(package.__path__, prefix):
            if module_name.endswith(".base") or module_name.endswith(".registry"):
                continue

            module = importlib.import_module(module_name)
            for item_name in dir(module):
                item = getattr(module, item_name)
                if isinstance(item, type) and issubclass(item, BaseTool) and item is not BaseTool:
                    tool_instance = item()
                    self.register(tool_instance)
