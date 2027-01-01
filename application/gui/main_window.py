"""
Main window orchestration for Afterlife application.
"""
import random
import threading
import time
from functools import partial
from tkinter import Menu, filedialog, messagebox, ttk
from tkinter.constants import BOTTOM, DISABLED, END, TOP, X, Y

from idlelib.tooltip import Hovertip

from application.helpers import actions, constants, themes
from application.helpers.callbacks import about_dialog_callback, destroy_root_callback, event_handler_callback
from application.config.settings import Settings
from application.gui.components.action_centre import ActionCentre
from application.gui.components.chatbot import Chatbot
from application.gui.components.command_panel import CommandPanel
from application.gui.components.header import Header
from application.gui.components.sidebar import SideBar
from application.gui.components.status_bar import StatusBar
from application.gui.styles.theme_manager import ThemeManager
from application.services.bot_service import BotService
from application.services.system_monitor import SystemMonitor
from application.services.wiki_service import WikiService


class Afterlife:
    """Main application window."""

    def __init__(self, root):
        self.root = root

        # Initialize services
        self.theme_manager = ThemeManager(root)
        self.theme = self.theme_manager.apply_theme()
        self.icon_loader = self.theme_manager.icon_loader if hasattr(self.theme_manager, 'icon_loader') else None
        self.bot_service = BotService()
        self.wiki_service = WikiService()
        self.system_monitor = SystemMonitor()

        # Initialize components
        self.header = None
        self.sidebar = None
        self.status_bar = None
        self.chatbot = None
        self.action_centre = None
        self.command_panel = None

        # Frames
        self.left_section_frame = None
        self.right_section_frame = None

        # Bot ready state
        self._bot_ready = False
        self._wiki_loaded = False

        # Initialize UI
        self._init_frames()
        self._init_components()

    def _init_frames(self):
        """Initialize main frames."""
        self.left_section_frame = ttk.Frame(self.root, style="Secondary.TFrame")
        self.right_section_frame = ttk.Frame(self.root, style="Secondary.TFrame")

    def _init_components(self):
        """Initialize all UI components."""
        # Header
        self.header = Header(self.root, self.theme)
        self.header.create_widgets()

        # Sidebar
        self.sidebar = SideBar(
            self.left_section_frame,
            self.theme,
            actions.SIDE_BAR_ACTIONS,
            self._event_handler
        )
        self.sidebar.create_widgets()

        # Command panel
        self.command_panel = CommandPanel(
            self.left_section_frame,
            self.theme,
            actions.IEXE_ACTIONS,
            self._event_handler
        )
        self.command_panel.create_widgets()

        # Chatbot
        self.chatbot = Chatbot(
            self.right_section_frame,
            self.theme,
            actions.CHATBOT_ACTIONS,
            self._event_handler
        )
        self.chatbot.create_widgets()

        # Action centre
        self.action_centre = ActionCentre(
            self.right_section_frame,
            self.theme,
            actions.ACTION_CENTRE_ACTIONS,
            self._event_handler
        )
        self.action_centre.create_widgets()

        # Status bar
        self.status_bar = StatusBar(
            self.root,
            self.theme,
            actions.STATUS_BAR_LABELS_LEFT,
            actions.STATUS_BAR_LABELS_RIGHT,
            actions.STATUS_BAR_ACTIONS,
            self._event_handler
        )
        self.status_bar.create_widgets()

    def apply_position(self):
        """Position all frames and widgets."""
        # Header
        self.header.frame.pack(side=TOP, fill=X, expand=0)

        # Status bar
        self.status_bar.frame.pack(side=BOTTOM, fill=X, expand=0)

        # Header widgets
        self.header.pack_widgets()

        # Main sections
        self.left_section_frame.pack(side="left", fill="both", expand=1)
        self.right_section_frame.pack(side="left", fill="both", expand=1)

        # Sidebar
        self.sidebar.frame.pack(side="left", fill=Y, expand=0)

        # Command panel frame and widgets
        self.command_panel.frame.pack(side=TOP, fill="both", expand=1)
        self.command_panel.prompt_text.pack(side=TOP, fill="both", expand=1)
        self.command_panel.pack_widgets()

        # Sidebar buttons
        self.sidebar.pack_widgets()

        # Chatbot
        self.chatbot.frame.pack(side=TOP, fill="both", expand=1)
        self.chatbot.pack_widgets()

        # Action centre
        self.action_centre.pack_widgets()
        self.action_centre.notebook.pack(side=TOP, fill="both", expand=1, padx=10, pady=10)

        # Status bar widgets
        self.status_bar.pack_widgets()

    def apply_styles(self):
        """Apply theme styles to non-ttk widgets."""
        self.root.config(bg=self.theme['root'])
        self.command_panel.prompt_text.config(
            bg=self.theme["primary_bg"],
            fg=self.theme["fg"]
        )
        self.command_panel.query_entry.config(
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"]
        )
        self.chatbot.chat_window_text.config(
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"]
        )
        self.chatbot.msg_entry.config(
            bg=self.theme["secondary_bg"],
            fg=self.theme["fg"]
        )

    def init_widgets(self):
        """Initialize widget content and start async operations."""
        # Set initial widget content
        self.header.set_welcome_message(constants.WELCOME_MSG)
        self.header.update_clock(time.strftime(" %I:%M %p - %A - %d %B %Y", time.localtime()))
        self.chatbot.set_placeholder("Type your message...")
        self.action_centre.enable_traversal()

        # Show loading message in chat
        self.chatbot.set_loading_message("Nicole is initializing...")

        # Start async operations
        self._start_async_initialization()

        # Start system monitoring
        self.system_monitor.add_callback(self._on_stats_update)
        self.system_monitor.start_monitoring()

        # Start clock update loop
        self._start_clock_update()

    def _start_async_initialization(self):
        """Start async initialization of bot and wiki."""
        # Initialize bot asynchronously
        self.bot_service.initialize_bot_async(self._on_bot_ready)

        # Fetch random wiki article asynchronously
        self.command_panel.set_query("> Loading random article...")
        self.wiki_service.fetch_random_article_async(self._on_random_article)

    def _on_bot_ready(self, bot):
        """Callback when bot is ready."""
        self._bot_ready = True
        self.chatbot.set_ready_message()

    def _on_random_article(self, article_title):
        """Callback when random article is fetched."""
        self._wiki_loaded = True
        if article_title:
            self.command_panel.set_query(f"> {article_title}")
            self._event_handler(event="fetch_wiki")
        else:
            self.command_panel.set_query("> ")
            self._event_handler(event="execute_subprocess", query="systeminfo")

    def _on_stats_update(self, stats):
        """Callback when system stats are updated."""
        label_info_left = [
            [self.theme["name"]],
            [stats["cpu_usage"]],
            [
                stats["virtual_memory_used"],
                stats["virtual_memory_total"],
                stats["virtual_memory_percent"]
            ],
            [
                stats["disk_used"],
                stats["disk_total"],
                stats["disk_percent"]
            ],
        ]
        label_info_right = [
            [stats["battery_usage"]],
            [time.strftime("%Hhrs %Mmin", time.localtime(time.time() - stats["boot_time"]))],
        ]

        self.status_bar.update_labels(label_info_left, label_info_right)

    def _start_clock_update(self):
        """Start the clock update loop."""
        def loop():
            self.header.update_clock(time.strftime(" %I:%M %p - %A - %d %B %Y", time.localtime()))
            self.root.after(1000, loop)

        loop()

    def init_keybinds(self):
        """Initialize keyboard bindings."""
        self.chatbot.msg_entry.bind("<Return>", partial(self._event_handler, "nicole_respond"))

        self.command_panel.query_entry.bind("<Control-Return>", partial(self._event_handler, "search_query"))
        self.command_panel.query_entry.bind("<Shift-Return>", partial(self._event_handler, "execute_cmd"))
        self.command_panel.query_entry.bind("<Alt-Return>", partial(self._event_handler, "fetch_wiki"))

        self.root.bind("<Control-s>", self._save_prompt_content)
        self.root.bind("<Control-S>", self._save_prompt_content)
        self.root.bind("<Control-t>", partial(self._update_app_theme, None))
        self.root.bind("<Control-T>", partial(self._update_app_theme, None))
        self.root.bind("<Control-Delete>", partial(self._event_handler, "clear_prompt"))

    def init_hovertips(self):
        """Initialize hovertips for widgets."""
        # Hovertips for chat window widgets
        for action_idx in range(len(self.chatbot.action_buttons)):
            Hovertip(
                anchor_widget=self.chatbot.action_buttons[action_idx],
                text=actions.CHATBOT_ACTIONS[action_idx]["label"],
                hover_delay=100
            )

        # Hovertips for status bar action widgets
        for action_idx in range(len(self.status_bar.action_buttons)):
            Hovertip(
                anchor_widget=self.status_bar.action_buttons[action_idx],
                text=actions.STATUS_BAR_ACTIONS[action_idx]["label"],
                hover_delay=100
            )

        # Hovertips for side bar action widgets
        for action_idx in range(len(self.sidebar.buttons)):
            Hovertip(
                anchor_widget=self.sidebar.buttons[action_idx],
                text=actions.SIDE_BAR_ACTIONS[action_idx]["label"],
                hover_delay=100
            )

    def _render_menu(self):
        """Render menu bar for the application."""
        menu_bar = Menu(self.root, tearoff=0)

        menu_item = Menu(menu_bar, tearoff=0)
        menu_item.add_command(label='About', command=about_dialog_callback)
        menu_item.add_separator()
        menu_item.add_command(label='Save Prompt', command=self._save_prompt_content, accelerator='Ctrl+S')
        menu_item.add_command(label='Clear Prompt', command=partial(self._event_handler, "clear_prompt"), accelerator='Ctrl+Del')
        menu_item.add_separator()

        theme_choice = Menu(menu_bar, tearoff=0)
        theme_choice.add_command(label="Random Theme", command=self._update_app_theme, accelerator='Ctrl+T')
        theme_choice.add_separator()

        for category, theme_list in themes.THEME_TYPES.items():
            theme_category = Menu(theme_choice, tearoff=0)

            for theme in theme_list:
                theme_category.add_command(label=theme, command=partial(self._update_app_theme, theme))
            theme_choice.add_cascade(label=category, menu=theme_category)

        menu_item.add_cascade(label="Themes", menu=theme_choice)
        menu_item.add_separator()
        menu_item.add_command(label='Send Feedback', command=partial(self._event_handler, "open_url", "https://github.com/raj-patra/afterlife/issues/new"))
        menu_item.add_command(label='Exit', command=partial(destroy_root_callback, self.root), accelerator='Alt+F4')
        menu_bar.add_cascade(label='Application', menu=menu_item)

        for label, items in actions.MENUS.items():
            item_menu = Menu(menu_bar, tearoff=0)
            for item in items:
                if type(item) is dict:
                    item_menu.add_command(
                        label=item["label"],
                        command=partial(self._event_handler, item["event"], item["query"])
                    )
                else:
                    item_menu.add_separator()
            menu_bar.add_cascade(label=label, menu=item_menu)

        self.root.config(menu=menu_bar)

    def _event_handler(self, event: str=None, query: str=None):
        """Central event handler for all UI events."""
        try:
            if event in ["start_app", "open_url"]:
                event_handler_callback(event=event, query=query)

            elif event == "clear_prompt":
                self.command_panel.clear_prompt()

            elif event == "execute_subprocess":
                self.command_panel.clear_prompt()
                response = event_handler_callback(event=event, query=query)
                self.command_panel.set_prompt_text(response.strip())

            elif event in ["search_query", "execute_cmd", "fetch_wiki"]:
                query = self.command_panel.get_query()
                if ">" in query:
                    query = query.split('>')[-1]

                # Validate query is not empty
                if not query or not query.strip():
                    return

                if event == "execute_cmd":
                    event_handler_callback(event="start_app", query="start cmd /k "+query)

                elif event == "fetch_wiki":
                    self.command_panel.clear_prompt()
                    response, _ = self.wiki_service.fetch_article(query)
                    self.command_panel.set_prompt_text(constants.WIKI.format(*response.values()))

                else:
                    event_handler_callback(event=event, query=query)

                self.command_panel.clear_query()
                self.command_panel.set_query("> ")

            elif event == "nicole_respond":
                if not self._bot_ready:
                    self.chatbot.add_message("System", "Nicole is still initializing, please wait...")
                    return

                query = self.chatbot.get_input()
                response = self.bot_service.respond(query)

                self.chatbot.add_message("You", query)
                self.chatbot.clear_input()
                self.chatbot.add_message("Nicole", response)

            elif event == "nicole_clear":
                self.chatbot.clear_chat()

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def _update_app_theme(self, theme=None, event=None):
        """Update the application theme."""
        if not theme:
            theme = self.theme_manager.get_random_theme()

        self.theme = self.theme_manager.apply_theme(theme)
        self.apply_styles()
        # Immediately update status bar to reflect new theme name
        stats = self.system_monitor.get_cached_stats()
        self._on_stats_update(stats)

    def _save_prompt_content(self, event=None):
        """Save prompt content to file."""
        handle = filedialog.asksaveasfile(
            mode="w",
            defaultextension='.txt',
            filetypes=[('Text', '*.txt'), ('All files', '*')]
        )
        if handle:
            handle.write(self.command_panel.prompt_text.get('1.0', 'end'))
            handle.close()
            messagebox.showinfo('Info', 'The contents of the Text Widget has been saved.')

    def cleanup(self):
        """Cleanup resources before closing."""
        self.system_monitor.stop_monitoring()
