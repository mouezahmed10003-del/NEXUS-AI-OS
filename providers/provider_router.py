from providers.provider_selector import ProviderSelector
from providers.provider_manager import ProviderManager

class ProviderRouter:

    def __init__(self):
        self.selector = ProviderSelector()
        self.manager = ProviderManager()

    def ask(self, task, prompt):
        provider = self.selector.choose(task)
        self.manager.set_provider(provider)
        return self.manager.ask(prompt)