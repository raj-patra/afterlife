"""
Command panel component for executing commands and fetching wiki articles.
"""
from functools import partial
from tkinter import ttk
from tkinter.constants import BOTH, LEFT, NORMAL, TOP, WORD
from tkinter import Entry, Text
from application.config.settings import Settings
from application.gui.utils.icon_loader import IconLoader


class CommandPanel:
    """Command panel component for command execution."""

    def __init__(self, parent, theme_dict, actions, event_handler):
        self.parent = parent
        self.theme = theme_dict
        self.actions_config = actions
        self.event_handler = event_handler
        self.icon_loader = IconLoader()
        self.frame = ttk.Frame(parent)
        self.prompt_text = None
        self.query_entry = None
        self.action_buttons = []

    def create_widgets(self):
        """Create command panel widgets."""
        self.prompt_text = Text(
            self.parent,
            bg=self.theme["primary_bg"],
            fg=self.theme["fg"],
            font=self.theme["font"],
            wrap=WORD,
            width=50,
            padx=20,
            pady=20,
        )

        self.query_entry = Entry(
            self.frame,
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"],
            font=self.theme["font"],
            bd=5,
            width=28,
            insertbackground="white",
        )

        # Action buttons
        for action in self.actions_config:
            button_image = self.icon_loader.load_icon(action["icon_file"])
            button = ttk.Button(
                self.frame,
                image=button_image,
                text=action["label"],
                style="Secondary.TButton",
                compound=LEFT,
                command=partial(self.event_handler, event=action["event"])
            )
            button.image = button_image  # Keep reference
            self.action_buttons.append(button)

    def pack_widgets(self):
        """Pack command panel widgets."""
        self.query_entry.pack(side=TOP, fill=BOTH, expand=1)

        for button in self.action_buttons:
            button.pack(side=LEFT, fill=BOTH, expand=1)

    def set_prompt_text(self, text):
        """Set the prompt text content."""
        if self.prompt_text:
            self.prompt_text.config(state="normal")
            self.prompt_text.delete('1.0', 'end')
            self.prompt_text.insert('end', text)
            self.prompt_text.config(state="disabled")

    def clear_prompt(self):
        """Clear the prompt text."""
        if self.prompt_text:
            self.prompt_text.config(state="normal")
            self.prompt_text.delete('1.0', 'end')
            self.prompt_text.config(state="disabled")

    def get_query(self):
        """Get the current query from the entry."""
        if self.query_entry:
            return self.query_entry.get()
        return ""

    def set_query(self, text):
        """Set the query entry text."""
        if self.query_entry:
            self.query_entry.delete(0, 'end')
            self.query_entry.insert(0, text)

    def clear_query(self):
        """Clear the query entry."""
        if self.query_entry:
            self.query_entry.delete(0, 'end')
