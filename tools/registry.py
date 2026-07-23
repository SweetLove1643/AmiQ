from tools.base import BaseTool
from tools.calendar_tool import CalendarTool
import logging

logger = logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ToolRegistry:
    def __init__(self) -> None:
        self._tools = {}
        self.build_register()

    def build_register(self):
        calendar = CalendarTool()
        self.register(tool=calendar)
        logger.info(f"Build register successfull!")

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def get(self, tool_name: str):
        if not self._tools:
            logger.info("No tools registered yet.")
            return None
        return self._tools.get(tool_name)

    def list_tools(self) -> list[str]:
        return list(self._tools.keys())
