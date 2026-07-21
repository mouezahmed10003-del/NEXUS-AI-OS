import os
import platform
import subprocess


class ComputerAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        apps = {
            "chrome": "start chrome",
            "notepad": "start notepad",
            "calculator": "start calc",
            "paint": "start mspaint",
            "cmd": "start cmd",
            "powershell": "start powershell",
            "explorer": "start explorer",
            "task manager": "start taskmgr",
        }

        folders = {
            "downloads": r'explorer "%USERPROFILE%\Downloads"',
            "desktop": r'explorer "%USERPROFILE%\Desktop"',
            "documents": r'explorer "%USERPROFILE%\Documents"',
            "pictures": r'explorer "%USERPROFILE%\Pictures"',
        }

        # Open Apps
        for app, run in apps.items():
            if cmd == f"open {app}" or cmd == app:
                subprocess.Popen(run, shell=True)
                return f"✅ {app.title()} opened."

        # Open Folders
        for folder, run in folders.items():
            if cmd == f"open {folder}":
                subprocess.Popen(run, shell=True)
                return f"✅ {folder.title()} opened."

        # Create Folder
        if cmd.startswith("create folder "):

            folder_name = command[len("create folder "):].strip()

            desktop = os.path.join(os.environ["USERPROFILE"], "Desktop")

            folder_path = os.path.join(desktop, folder_name)

            os.makedirs(folder_path, exist_ok=True)

            subprocess.Popen(f'explorer "{folder_path}"', shell=True)

            return f"✅ Folder '{folder_name}' created."

        # Create File
        if cmd.startswith("create file "):

            file_name = command[len("create file "):].strip()

            desktop = os.path.join(os.environ["USERPROFILE"], "Desktop")

            file_path = os.path.join(desktop, file_name)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write("")

            subprocess.Popen(f'notepad "{file_path}"', shell=True)

            return f"✅ File '{file_name}' created."

        # System Info
        if "system info" in cmd:
            return platform.platform()

        return None


computer = ComputerAgent()