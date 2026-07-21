import time

from providers.gemini_provider import GeminiProvider
from providers.openai_provider import OpenAIProvider
from providers.zchat_provider import ZChatProvider
from providers.claude_provider import ClaudeProvider
from providers.deepseek_provider import DeepSeekProvider
from config import DEFAULT_PROVIDER


class ProviderManager:

    def __init__(self):

        self.providers = {
            "gemini": GeminiProvider(),
            "openai": OpenAIProvider(),
            "zchat": ZChatProvider(),
            "claude": ClaudeProvider(),
            "deepseek": DeepSeekProvider(),
        }

        self.current = DEFAULT_PROVIDER

    def ask(self, prompt):

        # Retry 3 times
        for i in range(3):

            try:
                return self.providers[self.current].ask(prompt)

            except Exception as e:

                print(f"⚠ Retry {i+1}/3 : {e}")

                time.sleep(3)

        return "❌ AI server busy hai. 1 minute baad dobara try karein."

    def get_provider(self):
        return self.current

    def set_provider(self, provider):

        if provider in self.providers:
            self.current = provider
            return True

        return False