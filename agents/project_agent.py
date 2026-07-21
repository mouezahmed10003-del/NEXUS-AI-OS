from tools.project_database import ProjectDatabase

db = ProjectDatabase()


def create_project(name, description):
    db.create_project(name, description)
    return f"✅ Project '{name}' created successfully."


def list_projects():
    projects = db.get_projects()

    if not projects:
        return "No projects found."

    result = ""

    for project in projects:
        result += (
            f"ID: {project[0]}\n"
            f"Name: {project[1]}\n"
            f"Description: {project[2]}\n\n"
        )

    return result