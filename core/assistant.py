from core.brain import Brain


class Assistant:

    def __init__(self):
        self.brain = Brain()

    def process(self, user_input: str):

        user_input = user_input.strip()

        if not user_input:
            return "Please enter a message."

        return self.brain.think(user_input)


assistant = Assistant()