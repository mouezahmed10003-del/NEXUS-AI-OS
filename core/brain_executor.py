from brain.brain import brain
from agents.marketing_agent import marketing_agent
from agents.ecommerce_agent import ecommerce_agent
from agents.smart_memory_agent import smart_memory


class BrainExecutor:

    def execute(self, user_input):

        result = brain.process(user_input)

        agent = result["agent"]

        if agent == "marketing_agent":
            answer = marketing_agent.execute(user_input)

            if answer:
                return answer

        elif agent == "ecommerce_agent":
            answer = ecommerce_agent.execute(user_input)

            if answer:
                return answer

        # General AI + Smart Memory
        return smart_memory.execute(user_input)


brain_executor = BrainExecutor()