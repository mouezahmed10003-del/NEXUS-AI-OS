import platform
import os


class SystemAgent:

    def info(self):
        return {
            "OS": platform.system(),
            "Version": platform.version(),
            "Machine": platform.machine(),
            "Python": platform.python_version(),
            "Current Directory": os.getcwd()
        }