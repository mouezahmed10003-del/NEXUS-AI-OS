import webbrowser


class BrowserAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        # Open Website
        if cmd.startswith("open website "):
            website = command[len("open website "):].strip()

            if not website.startswith("http://") and not website.startswith("https://"):
                website = "https://" + website

            webbrowser.open(website)

            return f"✅ Opened {website}"

        # Google Search
        if cmd.startswith("search google "):
            query = command[len("search google "):].strip().replace(" ", "+")

            webbrowser.open(f"https://www.google.com/search?q={query}")

            return "✅ Google search opened."

        # YouTube Search
        if cmd.startswith("search youtube "):
            query = command[len("search youtube "):].strip().replace(" ", "+")

            webbrowser.open(
                f"https://www.youtube.com/results?search_query={query}"
            )

            return "✅ YouTube search opened."

        return None


browser = BrowserAgent()