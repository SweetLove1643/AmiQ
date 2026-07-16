class EmailAgent:
    def __init__(self) -> None:
        self.name = "EmailAgent"

    def handle(self, request: str) -> str:
        return f"Email agent received: {request}"
