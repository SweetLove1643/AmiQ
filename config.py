import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover
    load_dotenv = None

if load_dotenv is not None:
    load_dotenv()


@dataclass
class Settings:
    llm_provider: str = os.getenv("AMIQ_LLM_PROVIDER", "qwen")
    model_name: str = os.getenv("QWEN_MODEL", "Qwen2.5-3B-Instruct")
    debug: bool = os.getenv("AMIQ_DEBUG", "true").lower() == "true"


settings = Settings()
