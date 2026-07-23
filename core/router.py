from tools.registry import ToolRegistry
from core.planner import Plan
class Router:
    def __init__(self, tool_registry: ToolRegistry):
        self.tool_registry = tool_registry

    def execute(self, plans: list[Plan]) -> list[dict]:
        result = []
        for plan in plans:
            if plan.action == "llm":
                continue
            if plan.action == "tool":
                tool = self.tool_registry.get(plan.tool_name)
                if tool is None:
                    plan.status = "false"
                    result.append(plan)
                else:
                    execute_result = tool.execute(plan.task, plan.origin_input)
                    plan.status = "success"
                    plan.data = execute_result
                    result.append(plan)

        return result

    
        