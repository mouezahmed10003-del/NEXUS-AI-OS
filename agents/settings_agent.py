from core.settings import Settings

settings = Settings()


class SettingsAgent:

    def show(self):
        return settings.config

    def set(self, key, value):
        settings.set(key, value)
        return f"✅ {key} updated to {value}"

    def get(self, key):
        return settings.get(key)