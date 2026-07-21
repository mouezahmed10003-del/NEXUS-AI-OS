from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def ask(self, prompt):
        pass

    def is_available(self):
        return True

    def get_name(self):
        return self.__class__.__name__