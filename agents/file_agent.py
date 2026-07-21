import os
import shutil
import subprocess


class FileAgent:

    def __init__(self):
        self.desktop = os.path.join(os.environ["USERPROFILE"], "Desktop")

    def execute(self, command):

        cmd = command.lower().strip()

        # Create File
        if cmd.startswith("create file "):
            filename = command[len("create file "):].strip()

            path = os.path.join(self.desktop, filename)

            with open(path, "w", encoding="utf-8"):
                pass

            subprocess.Popen(f'notepad "{path}"', shell=True)

            return f"✅ File '{filename}' created."

        # Open File
        if cmd.startswith("open file "):
            filename = command[len("open file "):].strip()

            path = os.path.join(self.desktop, filename)

            if os.path.exists(path):
                os.startfile(path)
                return f"✅ Opened '{filename}'."

            return "❌ File not found."

        # Delete File
        if cmd.startswith("delete file "):
            filename = command[len("delete file "):].strip()

            path = os.path.join(self.desktop, filename)

            if os.path.exists(path):
                os.remove(path)
                return f"✅ Deleted '{filename}'."

            return "❌ File not found."

        # Rename File
        if cmd.startswith("rename file "):

            try:
                data = command[len("rename file "):]
                old_name, new_name = data.split(" to ")

                old_path = os.path.join(self.desktop, old_name.strip())
                new_path = os.path.join(self.desktop, new_name.strip())

                os.rename(old_path, new_path)

                return f"✅ Renamed to '{new_name.strip()}'."

            except Exception:
                return "❌ Use: rename file old.txt to new.txt"

        return None


file_agent = FileAgent()