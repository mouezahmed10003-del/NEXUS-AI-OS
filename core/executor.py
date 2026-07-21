from agents.project_agent import list_projects
from agents.research_agent import research
from agents.web_search_agent import WebSearchAgent
from agents.memory_agent import MemoryAgent
from agents.smart_memory_agent import smart_memory
from agents.settings_agent import SettingsAgent
from agents.status_agent import StatusAgent
from agents.help_agent import HelpAgent
from agents.computer_agent import computer
from agents.browser_agent import browser
from agents.file_agent import file_agent
from agents.pdf_agent import pdf_agent
from agents.marketing_agent import marketing_agent
from agents.ecommerce_agent import ecommerce_agent
from agents.task_manager_agent import task_manager
from agents.automation_agent import automation
from core.brain_executor import brain_executor

web = WebSearchAgent()
memory = MemoryAgent()
settings = SettingsAgent()
status = StatusAgent()
help_agent = HelpAgent()


class Executor:

    def execute(self, plan):

        action = plan["action"]

        if action == "status":
            return status.show()

        elif action == "help":
            return help_agent.show()

        elif action == "memory":
            return memory.show_memory()

        elif action == "clear_memory":
            return memory.clear()

        elif action == "settings":
            return settings.show()

        elif action == "projects":
            return list_projects()

        elif action == "research":
            return research(plan["data"])

        elif action == "search":
            return web.search(plan["data"])

        elif action == "chat":

            result = task_manager.execute(plan["data"])
            if result:
                return result

            result = automation.execute(plan["data"])
            if result:
                return result

            result = marketing_agent.execute(plan["data"])
            if result:
                return result

            result = ecommerce_agent.execute(plan["data"])
            if result:
                return result

            result = browser.execute(plan["data"])
            if result:
                return result

            result = computer.execute(plan["data"])
            if result:
                return result

            result = file_agent.execute(plan["data"])
            if result:
                return result

            result = pdf_agent.execute(plan["data"])
            if result:
                return result

            # Brain AI
            return brain_executor.execute(plan["data"])

        return "Unknown command."


executor = Executor()


def execute(plan):
    return executor.execute(plan)