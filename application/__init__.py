import gc
from tkinter import Tk

from application.helpers import themes
from application.gui.main_window import Afterlife
from application.config.settings import Settings


def init_app():
    gc.enable()

    root = Tk()
    root.config(bg=themes.THEMES[themes.DEFAULT_THEME]["root"], bd=Settings.WINDOW_BORDER)
    root.resizable(1, 1)
    root.geometry("{0}x{1}+0+0".format(root.winfo_screenwidth(), root.winfo_screenheight()))
    root.title("Afterlife")
    root.iconbitmap("assets/static/hud.ico")

    app = Afterlife(root=root)
    app.apply_position()
    app.apply_styles()
    app._render_menu()
    app.init_widgets()
    app.init_keybinds()
    app.init_hovertips()

    def on_closing():
        app.cleanup()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

    gc.collect()
