import customtkinter as ctk
from PIL import Image
from core.assistant import assistant

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("NEXUS AI OS")
app.geometry("1350x800")

# ================= Sidebar =================

sidebar = ctk.CTkFrame(app, width=230, corner_radius=0)
sidebar.pack(side="left", fill="y")

logo = ctk.CTkImage(
    light_image=Image.open("assets/logo/nexus_logo.png"),
    dark_image=Image.open("assets/logo/nexus_logo.png"),
    size=(90, 90)
)

ctk.CTkLabel(sidebar, image=logo, text="").pack(pady=(20, 10))

ctk.CTkLabel(
    sidebar,
    text="NEXUS AI",
    font=("Arial", 26, "bold")
).pack()

ctk.CTkLabel(
    sidebar,
    text="AI Operating System",
    font=("Arial", 13)
).pack(pady=(0, 25))

ctk.CTkButton(sidebar, text="💬 Chat").pack(fill="x", padx=15, pady=5)
ctk.CTkButton(sidebar, text="🧠 Memory").pack(fill="x", padx=15, pady=5)
ctk.CTkButton(sidebar, text="📋 Tasks").pack(fill="x", padx=15, pady=5)
ctk.CTkButton(sidebar, text="⚙ Settings").pack(fill="x", padx=15, pady=5)

# ================= Chat Area =================

chat_frame = ctk.CTkFrame(app)
chat_frame.pack(side="right", fill="both", expand=True)

chat_box = ctk.CTkTextbox(chat_frame, font=("Arial", 15))
chat_box.pack(fill="both", expand=True, padx=10, pady=10)

bottom = ctk.CTkFrame(chat_frame)
bottom.pack(fill="x", padx=10, pady=10)

entry = ctk.CTkEntry(
    bottom,
    placeholder_text="Type your message..."
)
entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

voice_btn = ctk.CTkButton(bottom, text="🎤", width=45)
voice_btn.pack(side="left", padx=5)

upload_btn = ctk.CTkButton(bottom, text="📎", width=45)
upload_btn.pack(side="left", padx=5)


def send_message():

    user = entry.get().strip()

    if not user:
        return

    chat_box.insert("end", f"\n👤 You\n{user}\n\n")

    app.update()

    chat_box.insert("end", "🤖 NEXUS is typing...\n")
    app.update()

    reply = assistant.process(user)

    chat_box.delete("end-2l", "end")

    chat_box.insert("end", f"🤖 NEXUS\n{reply}\n\n")

    entry.delete(0, "end")

    chat_box.see("end")


send_btn = ctk.CTkButton(
    bottom,
    text="Send",
    width=90,
    command=send_message
)
send_btn.pack(side="left", padx=5)

entry.bind("<Return>", lambda e: send_message())

if __name__ == "__main__":
    app.mainloop()