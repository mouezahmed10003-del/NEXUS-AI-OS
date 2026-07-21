from core.planner import create_plan
from core.executor import execute
from core.memory import save_memory


class Brain:

    def think(self, user_input):

        plan = create_plan(user_input)

        response = execute(plan)

        if response:
            save_memory(user_input, str(response))

        return response