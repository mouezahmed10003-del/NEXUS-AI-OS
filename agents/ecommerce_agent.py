from core.ai_engine import ask_ai


class EcommerceAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        prompts = {
            "product research": "Act as a professional e-commerce product researcher. ",
            "product title": "Write a high-converting product title. ",
            "product description": "Write a high-converting e-commerce product description. ",
            "product features": "Generate product features and benefits. ",
            "amazon listing": "Create a complete Amazon product listing. ",
            "shopify listing": "Create a complete Shopify product listing. ",
            "pricing strategy": "Suggest the best pricing strategy. ",
            "competitor analysis": "Analyze competitors for this product. ",
        }

        for key, prompt in prompts.items():
            if cmd.startswith(key):
                query = command[len(key):].strip()
                return ask_ai(prompt + query)

        return None


ecommerce_agent = EcommerceAgent()