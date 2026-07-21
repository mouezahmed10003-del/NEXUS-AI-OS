class ProviderSelector:

    def choose(self, task):

        if task == "coding":
            return "deepseek"

        elif task == "chat":
            return "gemini"

        elif task == "research":
            return "openai"

        return "gemini"