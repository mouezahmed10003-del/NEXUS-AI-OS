import os
from PyPDF2 import PdfReader


class PDFAgent:

    def execute(self, command):

        cmd = command.lower().strip()

        if not cmd.startswith("read pdf "):
            return None

        filename = command[len("read pdf "):].strip()

        desktop = os.path.join(os.environ["USERPROFILE"], "Desktop")
        pdf_path = os.path.join(desktop, filename)

        if not os.path.exists(pdf_path):
            return "❌ PDF not found."

        try:
            reader = PdfReader(pdf_path)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            if not text.strip():
                return "❌ No readable text found."

            return text[:5000]

        except Exception as e:
            return f"❌ {e}"


pdf_agent = PDFAgent()