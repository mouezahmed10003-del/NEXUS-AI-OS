def detect_intent(message):

    text = message.lower()

    intents = {
        "product": ["product", "winning", "niche", "find"],
        "competitor": ["competitor", "competition"],
        "profit": ["profit", "margin", "cost", "price"],
        "ad": ["ad", "facebook", "tiktok", "marketing"],
        "description": ["description", "shopify", "title"],
    }

    for intent, keywords in intents.items():
        for keyword in keywords:
            if keyword in text:
                return intent

    return "chat"