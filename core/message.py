from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Message:
    role: str
    content: str
    timestamp: Optional[str] = None
    metadata: dict = field(default_factory=dict)


@dataclass
class Conversation:
    messages: List[Message] = field(default_factory=list)

    def add_message(self, message: Message) -> None:
        self.messages.append(message)
