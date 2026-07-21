import logging
import os
from providers.base import LLMProvider
from transformers import AutoModelForCausalLM, AutoTokenizer

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class QwenProvider(LLMProvider):
    def __init__(self, 
                model: str | None = None,
                torch_dtype: str = "auto",
                device_map: str = "auto",) -> None:
        self.model_name = model or os.getenv("QWEN_MODEL", "Qwen/Qwen2.5-3B-Instruct")
        self.torch_dtype = torch_dtype
        self.device_map = device_map

        self.model = None
        self.tokenizer = None

        self._load_model()
    
    def _load_model(self) -> None:
        """
        Load tokenizer và model.
        """

        try:
            logger.info(f"Loading model: {self.model_name}")

            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name
            )

            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=self.torch_dtype,
                # device_map=self.device_map,
            )
            self.model.to("cpu")

            logger.info("Model loaded successfully.")

        except Exception as e:
            raise RuntimeError(
                f"Failed to load model '{self.model_name}'."
            ) from e

    def generate(
        self,
        history: list[dict[str, str]],
        prompt: str,
        system_prompt: str = "You are a helpful assistant.",
        max_new_tokens: int = 256,
    ) -> str:

        try:
            messages = (
                [{"role": "system", "content": system_prompt}]
                + [{"role": m.role, "content": m.content} for m in history]
                + [{"role": "user", "content": prompt}]
            )

            print(messages)

            text = self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )

            model_inputs = self.tokenizer(
                [text],
                return_tensors="pt",
            ).to(self.model.device)


            generated_ids = self.model.generate(
                **model_inputs,
                max_new_tokens=max_new_tokens,
            )

            generated_ids = [
                output_ids[len(input_ids):]
                for input_ids, output_ids in zip(
                    model_inputs.input_ids,
                    generated_ids,
                )
            ]


            return self.tokenizer.batch_decode(
                generated_ids,
                skip_special_tokens=True,
            )[0]

        except Exception as e:
            raise RuntimeError("Failed to generate response.") from e
