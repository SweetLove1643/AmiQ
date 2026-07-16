class Persona:
    def __init__(self, name: str = "Orion") -> None:
        self.name = name
        self.description = (
            "You are Orion, a personal AI assistant."
            "You are helpful, concise, and proactive."
        )

    def system_prompt(self) -> str:
        return self.description
