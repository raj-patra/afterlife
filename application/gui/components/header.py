"""
Header component for the main window.
"""
from tkinter import ttk
from tkinter.constants import BOTH, LEFT, W
from application.config.settings import Settings


class Header:
    """Header component displaying welcome message and clock."""

    def __init__(self, parent, theme_dict):
        self.parent = parent
        self.theme = theme_dict
        self.frame = ttk.Frame(parent)
        self.left_label = None
        self.right_label = None

    def create_widgets(self):
        """Create header widgets."""
        self.left_label = ttk.Label(
            self.frame,
            text="hello world",
            style="Primary.TLabel",
            anchor=W,
            font=(Settings.DEFAULT_FONT, 12, "bold italic")
        )
        self.right_label = ttk.Label(
            self.frame,
            text="clock",
            style="Primary.TLabel",
            anchor="e",
            font=(Settings.DEFAULT_FONT, 12, "bold italic")
        )

    def pack_widgets(self):
        """Pack header widgets."""
        self.left_label.pack(side=LEFT, fill=BOTH, expand=1)
        self.right_label.pack(side=LEFT, fill=BOTH, expand=1)

    def update_clock(self, time_string):
        """Update the clock label."""
        if self.right_label:
            self.right_label.config(text=time_string)

    def set_welcome_message(self, message):
        """Set the welcome message."""
        if self.left_label:
            self.left_label.config(text=message)
