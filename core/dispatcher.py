from agents.product_research import find_winning_product
from agents.competitor import competitor_analysis
from agents.product_score import product_score
from agents.ad_generator import generate_ad
from agents.product_description import generate_description

def run_agent(intent, message):

    if intent == "product":
        return find_winning_product(message)

    elif intent == "competitor":
        return competitor_analysis(message)

    elif intent == "score":
        return product_score(message)

    elif intent == "ad":
        return generate_ad(message)

    elif intent == "description":
        return generate_description(message)

    return None