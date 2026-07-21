from agents.settings_agent import SettingsAgent
from providers.provider_manager import ProviderManager
from core.cache import cache_size

settings = SettingsAgent()
manager = ProviderManager()


class StatusAgent:

    def show(self):
        return {
            "AI": "Online",
            "Memory": "Connected",
            "Database": "Connected",
            "Current Provider": manager.get_provider(),
            "Language": settings.get("language"),
            "Cache Entries": cache_size(),
            "Version": "1.0 Beta"
        }