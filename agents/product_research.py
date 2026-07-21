from core.ai_engine import ask_ai

def find_winning_product(niche):

    prompt = f"""
    You are a professional dropshipping expert.

    Find 1 winning product in the {niche} niche.

    Give:
    - Product Name
    - Why it can go viral
    - Target audience
    - Selling Price
    - Cost
    - Profit
    """

    return ask_ai(prompt)