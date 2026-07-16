from tools.base import BaseTool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: list[BaseTool] = []

    def register(self, tool: BaseTool) -> None:
        self._tools.append(tool)

    def execute(self, input_text: str) -> str:
        if not self._tools:
            return "No tools registered yet."
        return self._tools[0].execute(input_text)
