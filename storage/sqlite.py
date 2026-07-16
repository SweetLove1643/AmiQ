class SQLiteStore:
    def __init__(self) -> None:
        self.name = "sqlite"

    def save(self, key: str, value: str) -> None:
        print(f"Saving {key} to sqlite store")
