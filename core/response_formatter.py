class ResponseFormatter:

    def format(self, response):

        if isinstance(response, list):
            return "\n".join(f"• {item}" for item in response)

        return str(response)