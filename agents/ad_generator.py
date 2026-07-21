from core.ai_engine import ask_ai

def generate_ad(product):

    prompt = f"""
    Create a Facebook Ad and TikTok Ad for this product:

    {product}

    Include:
    - Headline
    - Facebook Ad
    - TikTok Ad
    - Call To Action
    """

    return ask_ai(prompt)