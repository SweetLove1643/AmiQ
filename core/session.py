from core.message import Conversation, Message


class SessionManager:
    def __init__(self) -> None:
        self.conversation = Conversation()

    def add_user_message(self, content: str) -> None:
        self.conversation.add_message(Message(role="user", content=content))

    def add_assistant_message(self, content: str) -> None:
        self.conversation.add_message(Message(role="assistant", content=content))

    def history(self) -> list[Message]:
        return self.conversation.messages
