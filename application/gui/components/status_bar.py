"""
Status bar component for displaying system information.
"""
from functools import partial
from tkinter import ttk
from tkinter.constants import BOTH, LEFT, RIGHT
from application.config.settings import Settings
from application.gui.utils.icon_loader import IconLoader


class StatusBar:
    """Status bar component displaying system stats and quick actions."""

    def __init__(self, parent, theme_dict, labels_left, labels_right, actions, event_handler):
        self.parent = parent
        self.theme = theme_dict
        self.labels_left_config = labels_left
        self.labels_right_config = labels_right
        self.actions_config = actions
        self.event_handler = event_handler
        self.icon_loader = IconLoader()
        self.frame = ttk.Frame(parent, style="Primary.TFrame")
        self.labels_left = []
        self.labels_right = []
        self.action_buttons = []

    def create_widgets(self):
        """Create status bar widgets."""
        # Left labels
        for label_widget in self.labels_left_config:
            label_image = self.icon_loader.load_icon(label_widget["icon_file"])
            label = ttk.Label(
                self.frame,
                image=label_image,
                style="Primary.TLabel",
                compound=LEFT,
                anchor="w"
            )
            label.image = label_image  # Keep reference
            self.labels_left.append(label)

        # Right labels
        for label_widget in self.labels_right_config:
            label_image = self.icon_loader.load_icon(label_widget["icon_file"])
            label = ttk.Label(
                self.frame,
                image=label_image,
                style="Primary.TLabel",
                compound=LEFT,
                anchor="w"
            )
            label.image = label_image  # Keep reference
            self.labels_right.append(label)

        # Action buttons
        for action in self.actions_config:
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
            self.action_buttons.append(button)

    def pack_widgets(self):
        """Pack status bar widgets."""
        for button in self.action_buttons:
            button.pack(side=RIGHT, fill=BOTH, expand=0)

        for label in self.labels_left:
            label.pack(side=LEFT, fill=BOTH, expand=0)

        for label in self.labels_right:
            label.pack(side=RIGHT, fill=BOTH, expand=0)

    def update_labels(self, label_info_left, label_info_right):
        """Update status bar labels with new data."""
        for label_idx in range(len(self.labels_left)):
            self.labels_left[label_idx].config(
                text=self.labels_left_config[label_idx]["text"].format(*label_info_left[label_idx])
            )

        for label_idx in range(len(self.labels_right)):
            self.labels_right[label_idx].config(
                text=self.labels_right_config[label_idx]["text"].format(*label_info_right[label_idx])
            )
