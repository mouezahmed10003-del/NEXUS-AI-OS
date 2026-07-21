from core.assistant import assistant


def route(user_input):
    return assistant.process(user_input)