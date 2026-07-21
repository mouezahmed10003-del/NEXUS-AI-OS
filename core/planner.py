class Planner:

    def create_plan(self, user_input):

        text = user_input.strip().lower()

        # Browser Commands
        if text.startswith("open website "):
            return {"action": "chat", "data": user_input}

        if text.startswith("search google "):
            return {"action": "chat", "data": user_input}

        if text.startswith("search youtube "):
            return {"action": "chat", "data": user_input}

        # AI Commands
        if text == "status":
            return {"action": "status"}

        if text == "help":
            return {"action": "help"}

        if text == "memory":
            return {"action": "memory"}

        if text == "clear memory":
            return {"action": "clear_memory"}

        if text == "settings":
            return {"action": "settings"}

        if text == "projects":
            return {"action": "projects"}

        if text.startswith("research "):
            return {
                "action": "research",
                "data": user_input[9:]
            }

        if text.startswith("search "):
            return {
                "action": "search",
                "data": user_input[7:]
            }

        return {
            "action": "chat",
            "data": user_input
        }


planner = Planner()


def create_plan(user_input):
    return planner.create_plan(user_input)