class PlannerAgent:
    def __init__(self) -> None:
        self.name = "PlannerAgent"

    def plan(self, request: str) -> str:
        return f"Plan for: {request}"
