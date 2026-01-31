import os
from openai import OpenAI


HF_API_URL = "https://router.huggingface.co/v1"


class LLMClient:
    def __init__(self) -> None:
        self.api_key = os.getenv("HF_TOKEN")
        self.client = None

    async def ask(self, prompt: str) -> str:
        if not self.api_key:
            self.api_key = os.getenv("HF_TOKEN")

        if not self.api_key:
            return "HF_TOKEN не задан"

        if self.client is None:
            self.client = OpenAI(
                base_url=HF_API_URL,
                api_key=self.api_key,
            )

        if len(prompt) > 1000:
            return "Вопрос слишком длинный"

        model_name = "moonshotai/Kimi-K2-Instruct-0905"
        try:
            completion = self.client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.7,
            )

            content = completion.choices[0].message.content
            if content:
                return content

            return "Неожиданный формат ответа от модели"

        except Exception as exc:
            return f"Ошибка API Hugging Face: {exc}"
