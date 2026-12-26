from groq import AsyncGroq


class GroqClient:
    def __init__(
        self,
        api_key: str,
        model: str,
        timeout: float = 30.0
    ):
        self.model = model
        self.client = AsyncGroq(
            api_key=api_key,
            timeout=timeout,
            max_retries=0
        )

    async def generate(self, message: str) -> dict:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant who give accurate answers."
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            temperature=0.2
        )

        return {
            "answer": response.choices[0].message.content or "",
            "model": response.model,
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens
        }