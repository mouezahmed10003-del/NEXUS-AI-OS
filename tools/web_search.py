from core.ai_engine import ask_ai


class WebSearch:

    def search(self, query):

        prompt = f"""
        Answer this query using your knowledge.

        Query:
        {query}

        If you are not sure, clearly say so.
        """

        return ask_ai(prompt)