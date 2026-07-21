from core.assistant import assistant
from voice.voice_engine import voice_engine

print("=" * 50)
print("🤖 NEXUS AI OS")
print("=" * 50)

print("\nType your message.")
print("Commands:")
print("  voice  -> Voice Mode")
print("  exit   -> Quit\n")

while True:

    user = input("👤 You: ").strip()

    if user.lower() == "exit":
        print("👋 Goodbye!")
        break

    if user.lower() == "voice":

        voice_engine.speak("Voice mode activated.")

        text = voice_engine.listen()

        if not text:
            print("❌ Voice not detected.")
            continue

        user = text

    try:
        response = assistant.process(user)

        print(f"\n🤖 NEXUS:\n{response}\n")

        try:
            voice_engine.speak(response)
        except Exception:
            pass

    except Exception as e:
        print(f"\n❌ Error: {e}\n")