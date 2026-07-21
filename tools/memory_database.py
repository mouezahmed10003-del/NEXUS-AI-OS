from tools.sqlite_manager import SQLiteManager


class MemoryDatabase:

    def __init__(self):
        self.db = SQLiteManager()

        self.db.execute("""
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT,
            ai TEXT
        )
        """)

    def save(self, user, ai):
        self.db.execute(
            "INSERT INTO memory (user, ai) VALUES (?, ?)",
            (user, ai)
        )

    def get_all(self, limit=20):
        return self.db.fetchall(
            "SELECT user, ai FROM memory ORDER BY id DESC LIMIT ?",
            (limit,)
        )

    def clear(self):
        self.db.execute("DELETE FROM memory")