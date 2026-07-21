from brain.planner import planner
from brain.reasoner import reasoner
from brain.decision import decision


class Brain:

    def process(self, user_input):

        plan = planner.create_plan(user_input)

        reasoning = reasoner.think(plan)

        selected_agent = decision.choose(reasoning)

        return {
            "plan": plan,
            "reasoning": reasoning,
            "agent": selected_agent
        }


brain = Brain()