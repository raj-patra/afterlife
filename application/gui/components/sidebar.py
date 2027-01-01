"""
Sidebar component for quick app access.
"""
from functools import partial
from tkinter import ttk
from tkinter.constants import BOTH, LEFT, TOP, Y
from application.config.settings import Settings
from application.gui.utils.icon_loader import IconLoader


class SideBar:
    """Sidebar component with quick access buttons."""

    def __init__(self, parent, theme_dict, actions, event_handler):
        self.parent = parent
        self.theme = theme_dict
        self.actions = actions
        self.event_handler = event_handler
        self.icon_loader = IconLoader()
        self.frame = ttk.Frame(parent, style="Primary.TFrame", borderwidth=Settings.SIDEBAR_BORDER)
        self.buttons = []

    def create_widgets(self):
        """Create sidebar buttons."""
        for action in self.actions:
            button_image = self.icon_loader.load_icon(action["icon_file"])
            button = ttk.Button(
                self.frame,
                image=button_image,
                style="Primary.TButton",
                command=partial(
                    self.event_handler,
                    event=action["event"],
                    query=action["query"]
                )
            )
            button.image = button_image  # Keep reference
            self.buttons.append(button)

    def pack_widgets(self):
        """Pack sidebar buttons."""
        for button in self.buttons:
            button.pack(side=TOP, fill=BOTH, expand=0, ipady=3)
