class Session:

    def __init__(self):
        self.user = {}
        self.project = {}
        self.history = []

    def set(self, key, value):
        self.user[key] = value

    def get(self, key):
        return self.user.get(key)

    def add_history(self, message):
        self.history.append(message)