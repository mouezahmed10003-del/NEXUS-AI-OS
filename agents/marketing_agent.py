from core.ai_engine import ask_ai


class MarketingAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        prompts = {
            "seo": "You are an SEO expert. ",
            "product description": "You are an e-commerce copywriter. ",
            "facebook ad": "You are a Facebook Ads expert. ",
            "google ad": "You are a Google Ads expert. ",
            "email": "You are an email marketing expert. ",
            "instagram caption": "You are an Instagram marketing expert. ",
            "hashtags": "Generate high-performing hashtags. ",
            "marketing strategy": "Create a complete digital marketing strategy. ",
        }

        for key, prompt in prompts.items():
            if cmd.startswith(key):
                user_text = command[len(key):].strip()
                return ask_ai(prompt + user_text)

        return None


marketing_agent = MarketingAgent()