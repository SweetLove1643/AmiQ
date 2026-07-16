from core.persona import Persona
from core.session import SessionManager
from memory.manager import MemoryManager
from tools.registry import ToolRegistry


class Brain:
    def __init__(self) -> None:
        self.persona = Persona()
        self.session = SessionManager()
        self.memory = MemoryManager()
        self.tools = ToolRegistry()

    def process(self, user_input: str) -> str:
        self.session.add_user_message(user_input)

        if self._needs_tool(user_input):
            tool_result = self.tools.execute(user_input)
            self.memory.save_note(f"Tool result: {tool_result}")
            response = f"[Tool] {tool_result}"
        else:
            response = (
                f"{self.persona.name}: I received your message: {user_input}"
            )

        self.session.add_assistant_message(response)
        return response

    def _needs_tool(self, user_input: str) -> bool:
        lowered = user_input.lower()
        return any(keyword in lowered for keyword in ["calendar", "email", "schedule", "reminder", "summarize"])
