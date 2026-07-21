from tools.sqlite_manager import SQLiteManager


class ProjectDatabase:

    def __init__(self):
        self.db = SQLiteManager()

        self.db.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT
        )
        """)

    def create_project(self, name, description):
        self.db.execute(
            "INSERT INTO projects (name, description) VALUES (?, ?)",
            (name, description)
        )

    def get_projects(self):
        return self.db.fetchall(
            "SELECT id, name, description FROM projects"
        )