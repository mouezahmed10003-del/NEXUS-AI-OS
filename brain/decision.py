class Decision:

    def choose(self, reasoning):

        task = reasoning["task"]

        if task == "marketing":
            return "marketing_agent"

        if task == "ecommerce":
            return "ecommerce_agent"

        return "assistant"


decision = Decision()