class ContextManager:

    def __init__(self):
        self.context = {}

    def update(self, key, value):
        self.context[key] = value

    def get(self, key, default=None):
        return self.context.get(key, default)

    def reset(self):
        self.context.clear()