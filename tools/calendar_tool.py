from tools.base import BaseTool


class CalendarTool(BaseTool):
    name = "calendar"

    def execute(self, input_text: str) -> str:
        return f"Calendar tool received: {input_text}"
