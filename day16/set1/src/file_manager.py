
import os


class AuditLogger:

    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        self.file = open(self.filename, "w", encoding="utf-8")
        return self

    def log(self, message):
        self.file.write(message + "\n")

    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()

        return False
