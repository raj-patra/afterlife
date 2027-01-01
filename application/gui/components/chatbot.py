"""
Chatbot component for Nicole.
"""
from functools import partial
from tkinter import ttk
from tkinter.constants import BOTH, DISABLED, END, FLAT, LEFT, NORMAL, TOP, WORD
from tkinter import Frame, Entry, Text, messagebox
from application.config.settings import Settings
from application.gui.utils.icon_loader import IconLoader


class Chatbot:
    """Chatbot component for Nicole."""

    def __init__(self, parent, theme_dict, actions, event_handler):
        self.parent = parent
        self.theme = theme_dict
        self.actions_config = actions
        self.event_handler = event_handler
        self.icon_loader = IconLoader()
        self.frame = Frame(parent, pady=1)
        self.header_label = None
        self.chat_window_text = None
        self.msg_entry = None
        self.action_buttons = []

    def create_widgets(self):
        """Create chatbot widgets."""
        self.header_label = ttk.Label(
            self.frame,
            style="Secondary.TLabel",
            text="Nicole - The Chatbot",
            anchor="w",
            font=(Settings.DEFAULT_FONT, 10, "bold italic")
        )

        self.chat_window_text = Text(
            self.frame,
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"],
            font=self.theme["font"],
            wrap=WORD,
            width=50,
            height=15,
            padx=20,
            pady=20,
            state=DISABLED,
            spacing1=1,
            spacing3=1,
        )

        self.msg_entry = Entry(
            self.frame,
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"],
            font=self.theme["font"],
            bd=5,
            insertbackground="white",
            relief=FLAT,
        )

        # Action buttons
        for action in self.actions_config:
            button_image = self.icon_loader.load_icon(action["icon_file"])
            button = ttk.Button(
                self.frame,
                image=button_image,
                style="Secondary.TButton",
                command=partial(self.event_handler, event=action["event"])
            )
            button.image = button_image  # Keep reference
            self.action_buttons.append(button)

    def pack_widgets(self):
        """Pack chatbot widgets."""
        self.header_label.pack(side=TOP, fill=BOTH, expand=0)
        self.chat_window_text.pack(side=TOP, fill=BOTH, expand=1)
        self.msg_entry.pack(side=LEFT, fill=BOTH, expand=1)

        for button in self.action_buttons:
            button.pack(side=LEFT, fill=BOTH, expand=0)

    def add_message(self, sender: str, message: str):
        """Add a message to the chat window."""
        if self.chat_window_text:
            self.chat_window_text.config(state=NORMAL)
            self.chat_window_text.insert(END, f"{sender}: {message}\n")
            self.chat_window_text.see(END)
            self.chat_window_text.config(state=DISABLED)

    def clear_chat(self):
        """Clear the chat window."""
        if self.chat_window_text:
            if messagebox.askyesno(title="Clear Content", message="Do you want to clear the contents of the chat window?"):
                self.chat_window_text.config(state=NORMAL)
                self.chat_window_text.delete('1.0', END)
                self.chat_window_text.config(state=DISABLED)

    def get_input(self):
        """Get the current input from the message entry."""
        if self.msg_entry:
            return self.msg_entry.get()
        return ""

    def clear_input(self):
        """Clear the message entry."""
        if self.msg_entry:
            self.msg_entry.delete(0, END)

    def set_placeholder(self, text):
        """Set placeholder text in the message entry."""
        if self.msg_entry:
            self.msg_entry.insert(END, text)

    def set_loading_message(self, message):
        """Show a loading message in the chat window."""
        self.add_message("System", message)

    def set_ready_message(self):
        """Show a ready message in the chat window."""
        self.add_message("System", "Nicole is ready to chat!")
