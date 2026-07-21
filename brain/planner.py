class Planner:

    def create_plan(self, user_input: str):

        text = user_input.lower().strip()

        if any(word in text for word in [
            "seo",
            "marketing",
            "keyword",
            "facebook",
            "instagram",
            "ads",
            "campaign"
        ]):
            return {
                "type": "marketing",
                "goal": user_input
            }

        if any(word in text for word in [
            "product",
            "shopify",
            "amazon",
            "daraz",
            "ecommerce",
            "store"
        ]):
            return {
                "type": "ecommerce",
                "goal": user_input
            }

        return {
            "type": "general",
            "goal": user_input
        }


planner = Planner()