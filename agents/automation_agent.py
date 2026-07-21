import os
import shutil
import subprocess


class AutomationAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        # Open multiple apps
        if cmd.startswith("open all "):

            apps = command[9:].split(",")

            for app in apps:
                app = app.strip()
                subprocess.Popen(f"start {app}", shell=True)

            return "✅ Apps open ho gaye."

        # Copy file
        elif cmd.startswith("copy file "):

            try:
                parts = command[10:].split(" to ")

                source = parts[0].strip()
                destination = parts[1].strip()

                shutil.copy2(source, destination)

                return "✅ File copy ho gayi."

            except:
                return "❌ File copy nahi ho saki."

        # Move file
        elif cmd.startswith("move file "):

            try:
                parts = command[10:].split(" to ")

                source = parts[0].strip()
                destination = parts[1].strip()

                shutil.move(source, destination)

                return "✅ File move ho gayi."

            except:
                return "❌ File move nahi ho saki."

        # Delete folder
        elif cmd.startswith("delete folder "):

            try:
                folder = command[14:].strip()

                shutil.rmtree(folder)

                return "🗑️ Folder delete ho gaya."

            except:
                return "❌ Folder delete nahi ho saka."

        return None


automation = AutomationAgent()