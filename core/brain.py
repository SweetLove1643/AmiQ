from core.persona import Persona
from core.session import SessionManager
from memory.manager import MemoryManager
from providers.mock import MockProvider
from providers.qwen import QwenProvider
from tools.registry import ToolRegistry
from config import settings


class Brain:
    def __init__(self) -> None:
        self.persona = Persona()
        self.session = SessionManager()
        self.memory = MemoryManager()
        self.tools = ToolRegistry()
        self.provider = self._build_provider()

    def _build_provider(self):
        if settings.llm_provider == "qwen":
            return QwenProvider()
        return MockProvider()

    def process(self, user_input: str) -> str:
        self.session.add_user_message(user_input)

        if self._needs_tool(user_input):
            tool_result = self.tools.execute(user_input)
            self.memory.save_note(f"Tool result: {tool_result}")
            response = f"[Tool] {tool_result}"
        else:
            try:
                prompt = f"User: {user_input}"
                response = self.provider.generate(
                    history=self.session.history(),
                    prompt=prompt,
                    system_prompt=self.persona.system_prompt()
                )
            except Exception as exc:
                response = f"{self.persona.name}: fallback response: {exc}"

        self.session.add_assistant_message(response)
        return response

    def _needs_tool(self, user_input: str) -> bool:
        lowered = user_input.lower()
        return any(keyword in lowered for keyword in ["calendar", "email", "schedule", "reminder", "summarize"])
