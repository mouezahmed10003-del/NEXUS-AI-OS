from datetime import datetime

class Logger:

    def log(self, message):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")