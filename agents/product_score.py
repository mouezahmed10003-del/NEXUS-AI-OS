from core.ai_engine import ask_ai

def product_score(product):

    prompt = f"""
    Analyze this product: {product}

    Give:
    - Product Score (0-100)
    - Buy / Test / Skip
    - Success Chance
    - Profit Potential
    """

    return ask_ai(prompt)