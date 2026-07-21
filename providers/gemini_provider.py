import time
from google import genai
from config import GEMINI_API_KEY
from providers.base_provider import BaseProvider


class GeminiProvider(BaseProvider):

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def ask(self, prompt):

        final_prompt = f"""
Tum NEXUS AI ho.

Rules:
- Hamesha Roman Urdu me jawab do.
- Jawab short aur professional ho.
- Agar user English mange tab hi English me jawab do.

User:
{prompt}
"""

        models = [
            "gemini-2.5-flash",
            "gemini-2.5-flash-lite",
            "gemini-2.0-flash"
        ]

        for model in models:

            for attempt in range(3):

                try:

                    response = self.client.models.generate_content(
                        model=model,
                        contents=final_prompt,
                    )

                    return response.text

                except Exception:

                    time.sleep(2)

        return "❌ Gemini server busy hai. Thori dair baad dobara try karo."