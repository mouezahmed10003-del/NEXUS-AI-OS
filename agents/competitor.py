from core.ai_engine import ask_ai

def competitor_analysis(product):

    prompt = f"""
    You are a professional dropshipping expert.

    Analyze this product: {product}

    Give:
    - Competition
    - Difficulty (1-10)
    - Best country
    - Success chance
    """

    return ask_ai(prompt)