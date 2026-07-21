import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gui.app import app
from gui.splash import SplashScreen


def start():

    app.withdraw()          # Main window hide

    splash = SplashScreen(app)

    def show_main():
        splash.destroy()
        app.deiconify()     # Main window show

    app.after(4000, show_main)

    app.mainloop()


if __name__ == "__main__":
    start()