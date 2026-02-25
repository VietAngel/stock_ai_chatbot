"""
Real Gemini integration với google-generativeai.
Cần GEMINI_API_KEY trong .env
"""

import asyncio
from typing import AsyncGenerator

import google.generativeai as genai

from app.core.config import settings

# Configure API key
genai.configure(api_key=settings.gemini_api_key)


class GeminiClient:
    """Real Gemini client với streaming support."""

    def __init__(self):
        self.model = genai.GenerativeModel("gemini-2.0-flash-exp")

    async def generate(self, prompt: str, system_prompt: str = "") -> str:
        """Generate full response."""
        try:
            # Real Gemini call
            response = self.model.generate_content(
                system_prompt + "\n\n" + prompt,
                generation_config={"temperature": 0.3, "max_output_tokens": 2048},
            )
            return response.text
        except Exception as e:
            return f"LLM Error: {str(e)} (Fallback to mock)"

    async def stream(
        self, prompt: str, system_prompt: str = ""
    ) -> AsyncGenerator[str, None]:
        """Stream tokens realtime."""
        try:
            stream = self.model.generate_content_async(
                system_prompt + "\n\n" + prompt, stream=True
            )

            async for chunk in stream:
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            yield f"Stream error: {str(e)}"


# Global singleton
_gemini_client: GeminiClient | None = None


def get_llm_client() -> GeminiClient:
    global _gemini_client
    if _gemini_client is None:
        _gemini_client = GeminiClient()
    return _gemini_client
