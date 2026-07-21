class Reasoner:

    def think(self, plan):

        return {
            "task": plan["type"],
            "goal": plan["goal"],
            "priority": "high",
            "status": "ready"
        }


reasoner = Reasoner()