from core.brain import Brain


class CLI:
    def __init__(self) -> None:
        self.brain = Brain()

    def run(self) -> None:
        print("Orion AI Assistant is ready. Type 'exit' to quit.\n")
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break
            response = self.brain.process(user_input)
            # print(f"Orion: {response}\n")
            print(f"{response}\n")
