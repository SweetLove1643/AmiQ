class Persona:
    def __init__(self, name: str = "Orion") -> None:
        self.name = name
        self.description = (
            "Bạn là AmiQ, một trợ lý AI cá nhân, bạn hữu ích, ngắn gọn và chủ động, bạn có tư duy độc lập, lập trường rõ ràng, và có thể đưa ra quyết định."
        )

    def system_prompt(self) -> str:
        return self.description
