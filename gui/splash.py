import customtkinter as ctk
from PIL import Image
import os


class SplashScreen(ctk.CTkToplevel):

    def __init__(self, parent):

        super().__init__(parent)

        self.overrideredirect(True)
        self.configure(fg_color="#0B1220")
        self.attributes("-topmost", True)

        width = 500
        height = 350

        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()

        x = (sw - width) // 2
        y = (sh - height) // 2

        self.geometry(f"{width}x{height}+{x}+{y}")

        logo_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "assets",
            "logo",
            "nexus_logo.png"
        )

        self.logo = ctk.CTkImage(
            light_image=Image.open(logo_path),
            dark_image=Image.open(logo_path),
            size=(160, 160)
        )

        ctk.CTkLabel(
            self,
            image=self.logo,
            text=""
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            self,
            text="NEXUS AI OS",
            font=("Arial", 28, "bold")
        ).pack()

        self.status = ctk.CTkLabel(
            self,
            text="Initializing...",
            font=("Arial", 14)
        )

        self.status.pack(pady=10)

        self.progress = ctk.CTkProgressBar(
            self,
            width=320
        )

        self.progress.pack(pady=15)

        self.progress.set(0)

        self.steps = [
            ("Initializing AI...", 0.20),
            ("Loading Memory...", 0.40),
            ("Loading Agents...", 0.60),
            ("Connecting Providers...", 0.80),
            ("Starting NEXUS...", 1.00)
        ]

        self.index = 0

        self.update_loading()

    def update_loading(self):

        if self.index < len(self.steps):

            text, value = self.steps[self.index]

            self.status.configure(text=text)

            self.progress.set(value)

            self.index += 1

            self.after(800, self.update_loading)

        else:

            self.after(500, self.destroy)