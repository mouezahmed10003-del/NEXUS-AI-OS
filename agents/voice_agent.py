import speech_recognition as sr
import pyttsx3


class VoiceAgent:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 170)

    def speak(self, text):

        self.engine.say(text)

        self.engine.runAndWait()

    def listen(self):

        with sr.Microphone() as source:

            print("🎤 Listening...")

            self.recognizer.adjust_for_ambient_noise(source)

            audio = self.recognizer.listen(source)

        try:

            return self.recognizer.recognize_google(audio)

        except Exception:

            return None


voice = VoiceAgent()