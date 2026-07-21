class EventManager:

    def __init__(self):
        self.events = {}

    def register(self, event_name, callback):
        self.events[event_name] = callback

    def trigger(self, event_name, *args, **kwargs):
        if event_name in self.events:
            return self.events[event_name](*args, **kwargs)