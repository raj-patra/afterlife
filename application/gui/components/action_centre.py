"""
Action centre component with tabbed interface.
"""
from collections import deque
from functools import partial
from tkinter import ttk
from tkinter.constants import BOTH, LEFT, TOP
from application.config.settings import Settings


class ActionCentre:
    """Action centre component with tabbed interface."""

    def __init__(self, parent, theme_dict, actions_config, event_handler):
        self.parent = parent
        self.theme = theme_dict
        self.actions_config = actions_config
        self.event_handler = event_handler
        self.notebook = ttk.Notebook(parent)
        self.button_styles = deque(["Primary.TButton", "Secondary.TButton"])
        self.buttons = []

    def create_widgets(self):
        """Create action centre widgets."""
        for section, items in self.actions_config.items():
            notebook_frame = ttk.Frame(self.notebook)

            for action_row in items:
                action_frame = ttk.Frame(notebook_frame)
                action_frame.pack(side=TOP, fill=BOTH, expand=1)

                for actionn in action_row:
                    button = ttk.Button(
                        action_frame,
                        text=actionn["label"],
                        style=self.button_styles[0],
                        command=partial(
                            self.event_handler,
                            event=actionn["event"],
                            query=actionn["query"]
                        )
                    )
                    self.buttons.append(button)
                    self.button_styles.rotate(1)

            self.notebook.add(notebook_frame, text=section)

    def pack_widgets(self):
        """Pack action centre widgets."""
        self.notebook.pack(side=TOP, fill=BOTH, expand=1, padx=10, pady=10)

        for button in self.buttons:
            button.pack(side=LEFT, fill=BOTH, expand=1)

    def enable_traversal(self):
        """Enable keyboard traversal for tabs."""
        self.notebook.enable_traversal()
