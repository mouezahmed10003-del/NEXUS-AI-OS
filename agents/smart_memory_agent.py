from core.memory import get_memory
from core.ai_engine import ask_ai


class SmartMemoryAgent:

    def execute(self, user_input):

        history = get_memory(20)

        prompt = f"""
Tum NEXUS ho.

Previous Memory:
{history}

Current User:
{user_input}

Rules:
- Agar memory relevant ho to use karo.
- Agar relevant na ho to ignore karo.
- Roman Urdu me naturally jawab do.
- User ke goals aur preferences yaad rakho.
- Chhota aur useful jawab do.
"""

        return ask_ai(prompt)


smart_memory = SmartMemoryAgent()