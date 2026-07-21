class ErrorHandler:

    def handle(self, error):
        print(f"❌ Error: {error}")

    def safe_execute(self, func, *args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            self.handle(e)
            return None