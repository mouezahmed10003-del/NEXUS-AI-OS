from core.ai_engine import ask_ai
from core.executor import execute
from core.memory import save_memory, get_memory

def chat_with_ai(message):

    history = get_memory()

    result = execute(message)

    if result:
        reply = result
    else:
        prompt = f"""
You are NEXUS AI OS.

Previous Conversation:
{history}

Reply in Roman Urdu.
Maximum 5 lines.

User:
{message}
"""
        reply = ask_ai(prompt)

    save_memory(message, reply)

    return reply