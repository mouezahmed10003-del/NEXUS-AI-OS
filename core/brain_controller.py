from core.task_classifier import TaskClassifier
from providers.provider_router import ProviderRouter

class BrainController:

    def __init__(self):
        self.classifier = TaskClassifier()
        self.router = ProviderRouter()

    def process(self, message):
        task = self.classifier.classify(message)
        return self.router.ask(task, message)