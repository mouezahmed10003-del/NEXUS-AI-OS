class Settings:

    def __init__(self):
        self.config = {
            "provider": "gemini",
            "language": "Roman Urdu",
            "theme": "dark",
            "voice": False
        }

    def get(self, key):
        return self.config.get(key)

    def set(self, key, value):
        self.config[key] = value