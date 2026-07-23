from core.persona import Persona
from core.session import SessionManager
from core.planner import Planner
from core.router import Router
from memory.manager import MemoryManager
from providers.mock import MockProvider
from providers.qwen import QwenProvider
from tools.registry import ToolRegistry
from config import settings
import json

class Brain:
    def __init__(self) -> None:
        self.persona = Persona()
        self.session = SessionManager()
        self.memory = MemoryManager()
        self.tools = ToolRegistry()
        self.planner = Planner()
        self.router = Router(self.tools)
        self.provider = self._build_provider()

    def _build_provider(self):
        if settings.llm_provider == "qwen":
            return QwenProvider()
        return MockProvider()

    def process(self, user_input: str) -> str:
        self.session.add_user_message(user_input)

        plans = self.planner.create_plan(user_input=user_input)

        tool_results = self.router.execute(plans=plans) 
        messages = self.build_message(self.session.history(), tool_results=tool_results) 

        try:
            response = self.provider.generate(messages=messages)
        except Exception as exc:
            response = f"{self.persona.name}: fallback response: {exc}"

        self.session.add_assistant_message(response)
        return response

    def build_message(self, history, tool_results):
        messages = [
            {
                "role": "system",
                "content": self.persona.system_prompt(),
            }
        ]

        messages.extend(
            {
                "role": m.role,
                "content": m.content,
            }
            for m in history
        )

        if tool_results:
            tool_context = ["Sau đây là kết quả được trả về bởi các công cụ bên ngoài:\n"]

            for t in tool_results:
                tool_context.append(
                    f"""Tool: {t.tool_name}
                    Task: {t.task}
                    Status: {t.status}
                    Result:
                    {json.dumps(t.data, ensure_ascii=False, indent=2)}
                    ------------------------------
                    """
                )

            messages.append(
                {
                    "role": "system",
                    "content": "\n".join(tool_context),
                }
            )

        return messages