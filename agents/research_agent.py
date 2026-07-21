from core.ai_engine import ask_ai


def research(topic):

    prompt = f"""
    Research this topic:

    {topic}

    Give:
    - Overview
    - Advantages
    - Disadvantages
    - Conclusion

    Keep the answer short.
    """

    return ask_ai(prompt)