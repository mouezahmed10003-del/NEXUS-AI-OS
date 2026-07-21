from tools.memory_database import MemoryDatabase

db = MemoryDatabase()


def save_memory(user, ai):
    db.save(user, ai)


def get_memory(limit=20):
    rows = db.get_all(limit)

    history = ""

    for user, ai in reversed(rows):
        history += f"User: {user}\n"
        history += f"AI: {ai}\n\n"

    return history


def clear_memory():
    db.clear()




def search_memory(keyword):
    rows = db.get_all(100)

    results = []

    keyword = keyword.lower()

    for user, ai in rows:
        if keyword in user.lower() or keyword in ai.lower():
            results.append((user, ai))

    return results