class TaskClassifier:

    def classify(self, message):

        text = message.lower()

        if any(word in text for word in ["code", "python", "bug", "program"]):
            return "coding"

        elif any(word in text for word in ["research", "search", "find"]):
            return "research"

        return "chat"