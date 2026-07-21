import sqlite3


class TaskManagerAgent:

    def __init__(self):

        self.conn = sqlite3.connect("tasks.db", check_same_thread=False)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT,
            status TEXT
        )
        """)

        self.conn.commit()

    def execute(self, command):

        cmd = command.strip()

        if cmd.lower().startswith("add task "):

            task = cmd[9:].strip()

            self.cursor.execute(
                "INSERT INTO tasks(task, status) VALUES(?, ?)",
                (task, "Pending")
            )

            self.conn.commit()

            return f"✅ Task add ho gaya: {task}"

        elif cmd.lower() == "list tasks":

            self.cursor.execute(
                "SELECT id, task, status FROM tasks"
            )

            rows = self.cursor.fetchall()

            if not rows:
                return "📋 Koi task nahi hai."

            result = ""

            for row in rows:
                result += f"{row[0]}. {row[1]} [{row[2]}]\n"

            return result

        elif cmd.lower().startswith("complete task "):

            task_id = cmd[14:].strip()

            self.cursor.execute(
                "UPDATE tasks SET status='Completed' WHERE id=?",
                (task_id,)
            )

            self.conn.commit()

            return "✅ Task complete ho gaya."

        elif cmd.lower().startswith("delete task "):

            task_id = cmd[12:].strip()

            self.cursor.execute(
                "DELETE FROM tasks WHERE id=?",
                (task_id,)
            )

            self.conn.commit()

            return "🗑️ Task delete ho gaya."

        return None


task_manager = TaskManagerAgent()