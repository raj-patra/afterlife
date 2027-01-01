"""
Theme manager for applying themes to the application.
"""
from tkinter import ttk
from tkinter.constants import FLAT, GROOVE
from application.helpers import themes
from application.config.settings import Settings


class ThemeManager:
    """Manager for applying and managing themes."""

    def __init__(self, root):
        self.root = root
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.current_theme = Settings.DEFAULT_THEME

    def apply_theme(self, theme_name=None):
        """
        Apply a theme to the application.
        If theme_name is None, uses the default theme.
        """
        theme_name = theme_name or Settings.DEFAULT_THEME
        self.current_theme = theme_name

        theme = themes.THEMES[theme_name]
        theme_dict = {
            "name": theme_name,
            "root": theme['root'],
            "primary_bg": theme['primary'],
            "secondary_bg": theme['secondary'],
            "fg": theme['fg'],
            "font": (Settings.DEFAULT_FONT, 10),
        }

        # Configure ttk styles
        self.style.configure("Primary.TFrame", background=theme_dict["primary_bg"])
        self.style.configure("Secondary.TFrame", background=theme_dict["secondary_bg"])

        self.style.configure("Secondary.Entry.TLabel",
            background=theme_dict["secondary_bg"], foreground=theme_dict["fg"],
            font=theme_dict["font"], borderwidth=10, padding=10,
        )

        self.style.configure("Primary.TLabel",
            background=theme_dict["primary_bg"], foreground=theme_dict["fg"],
            font=theme_dict["font"], relief=FLAT, padding=10,
        )

        self.style.configure("Secondary.TLabel",
            background=theme_dict["secondary_bg"], foreground=theme_dict["fg"],
            font=theme_dict["font"], relief=FLAT, width=20, padding=10,
        )

        self.style.configure("Primary.TButton",
            background=theme_dict["primary_bg"], foreground=theme_dict["fg"],
            font=theme_dict["font"], width=3,
            anchor="center", justify="center", cursor="hand1"
        )
        self.style.map("Primary.TButton",
            background=[("active", theme_dict["primary_bg"]), ("pressed", theme_dict["primary_bg"])],
            relief=[('pressed', FLAT), ('!pressed', FLAT)],
            borderwidth=[("active", 6)],
        )

        self.style.configure("Secondary.TButton",
            background=theme_dict["secondary_bg"], foreground=theme_dict["fg"],
            font=theme_dict["font"], width=3,
            anchor="center", justify="center"
        )
        self.style.map("Secondary.TButton",
            background=[("active", theme_dict["secondary_bg"]), ("pressed", theme_dict["secondary_bg"])],
            relief=[('pressed', FLAT), ('!pressed', FLAT)],
            borderwidth=[("active", 5)],
        )

        self.style.configure("TNotebook", background=theme_dict["secondary_bg"], borderwidth=0)
        self.style.configure("TNotebook.Tab", background=theme_dict["primary_bg"],
            foreground=theme_dict["fg"], borderwidth=0, font=theme_dict["font"])
        self.style.map("TNotebook.Tab", background=[("!selected", theme_dict["secondary_bg"])],
            relief=[('pressed', FLAT), ('!pressed', GROOVE)])

        # Configure root
        self.root.config(bg=theme_dict['root'])

        return theme_dict

    def get_theme_dict(self, theme_name=None):
        """Get the theme dictionary for a theme."""
        theme_name = theme_name or self.current_theme
        theme = themes.THEMES[theme_name]
        return {
            "name": theme_name,
            "root": theme['root'],
            "primary_bg": theme['primary'],
            "secondary_bg": theme['secondary'],
            "fg": theme['fg'],
            "font": (settings.DEFAULT_FONT, 10),
        }

    def get_random_theme(self):
        """Get a random theme name."""
        import random
        return random.choice(list(themes.THEMES.keys()))
