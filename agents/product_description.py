from core.ai_engine import ask_ai

def generate_description(product):

    prompt = f"""
    Write a professional Shopify product description for:

    {product}

    Include:
    - Product Title
    - Description
    - 5 Features
    - Call To Action
    """

    return ask_ai(prompt)