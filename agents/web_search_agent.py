from providers.web_provider import WebProvider
from core.ai_engine import ask_ai

web = WebProvider()


class WebSearchAgent:

    def search(self, query):

        try:
            result = web.search(query)

            if "results" not in result:
                return "No results found."

            text = ""

            for item in result["results"]:
                text += f"{item['title']}\n"
                text += f"{item.get('content', '')}\n\n"

            prompt = f"""
Summarize these web search results clearly.

Question:
{query}

Results:
{text}
"""

            return ask_ai(prompt)

        except Exception as e:
            return f"Web Search Error: {e}"