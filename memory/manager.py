class MemoryManager:
    def __init__(self) -> None:
        self.notes: list[str] = []

    def save_note(self, content: str) -> None:
        self.notes.append(content)

    def list_notes(self) -> list[str]:
        return self.notes
