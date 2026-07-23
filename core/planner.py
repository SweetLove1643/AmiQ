from dataclasses import dataclass
from typing import List, Dict, Any, Optional
import logging

logger = logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@dataclass
class Plan:
    action: str
    origin_input: str
    tool_name: str | None = None
    task: str | None = None
    params: dict[str, Any] | None = None
    status: str | None = None
    data: Any | None = None

class Planner:
    def __init__(self):
        pass

    def create_plan(self, user_input: str) -> List[Plan]:
        user_input_lower = user_input.lower()

        plans = []

        if "calendar" in user_input_lower or "lịch" in user_input_lower:
            plans.append(
                Plan(
                    action="tool",
                    tool_name="calendar", 
                    task="create",
                    origin_input=user_input
                )
            )

        if "search" in user_input_lower or "tìm kiếm" in user_input_lower:
            plans.append(
                Plan(
                    action="tool",
                    tool_name="web_search",
                    task="search_info",
                    origin_input=user_input
                )
            )

        plans.append(
            Plan(
                action="llm",
                origin_input=user_input
            )
        )

        return plans