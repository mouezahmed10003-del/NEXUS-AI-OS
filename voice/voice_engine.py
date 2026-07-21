import pyttsx3
import speech_recognition as sr


class VoiceEngine:

    def __init__(self):
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()

        self.engine.setProperty("rate", 180)

    def speak(self, text):

        if not text:
            return

        print(f"\n🔊 NEXUS: {text}")

        short_text = str(text).replace("\n", " ")

        if len(short_text) > 180:
            short_text = short_text[:180] + "..."

        self.engine.say(short_text)
        self.engine.runAndWait()

    def listen(self):

        with sr.Microphone() as source:

            print("🎤 Listening...")

            self.recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)

            print(f"👤 You: {text}")

            return text.lower()

        except Exception:
            return None


voice_engine = VoiceEngine()