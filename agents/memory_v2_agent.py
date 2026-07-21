from core.memory import get_memory
from core.ai_engine import ask_ai


class MemoryV2Agent:

    def execute(self, user_input):

        history = get_memory(10)

        prompt = f"""
Previous Conversation:

{history}

Current User:
{user_input}

Instructions:
- Previous conversation ko samajh kar jawab do.
- Roman Urdu me naturally baat karo.
- Agar history relevant na ho to ignore kar do.
"""

        return ask_ai(prompt)


memory_v2 = MemoryV2Agent()