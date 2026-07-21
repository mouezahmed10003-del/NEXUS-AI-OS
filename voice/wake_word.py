from voice.voice_engine import voice_engine


WAKE_WORD = "nexus"


def wait_for_wake_word():

    while True:

        text = voice_engine.listen()

        if text and WAKE_WORD in text:
            voice_engine.speak("Yes, I'm listening.")
            return True