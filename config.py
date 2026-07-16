from dataclasses import dataclass


@dataclass
class Settings:
    llm_provider: str = "mock"
    model_name: str = "default"
    debug: bool = True


settings = Settings()
