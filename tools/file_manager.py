class FileManager:

    def read_file(self, path):
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    def write_file(self, path, content):
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)