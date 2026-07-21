from core.workflow import Workflow

class Orchestrator:

    def __init__(self):
        self.workflow = Workflow()

    def add_task(self, task):
        self.workflow.add_step(task)

    def execute(self):
        return self.workflow.run()