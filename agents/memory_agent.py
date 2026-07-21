from core.memory import get_memory, clear_memory


class MemoryAgent:

    def show_memory(self):
        return get_memory()

    def clear(self):
        clear_memory()
        return "✅ Memory cleared successfully."