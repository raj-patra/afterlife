# Afterlife - Agent Documentation

## Project Overview

**Afterlife** is a minimalistic HUD (Heads-Up Display) application for Windows that brings important system functions, commands, and utilities to the user's fingertips. It provides a centralized interface for:

- **System Monitoring**: Real-time display of CPU usage, memory, disk space, battery status, and system uptime
- **Quick Application Access**: Launch Windows built-in apps (Calculator, Calendar, Notepad, Paint, etc.) and third-party apps
- **Web Utilities**: Quick access to online tools (file converters, photo editors, speed tests, Wikipedia, etc.)
- **System Health Check**: Execute diagnostic commands and view system information
- **AI Chatbot**: "Nicole" - a conversational bot powered by AIML (Artificial Intelligence Markup Language)
- **Command Execution**: Execute system commands and search the web directly from the interface

The application is built with Python using `tkinter` for the GUI and supports 50+ customizable themes.

---

## File Structure

```
afterlife/
├── afterlife.py              # Main entry point
├── startup.xml               # AIML startup configuration
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── .gitignore               # Git ignore rules
│
├── application/             # Main application package
│   ├── __init__.py          # App initialization and bootstrap
│   ├── gui.py               # Main GUI implementation (496 lines)
│   ├── nicole.py            # Chatbot implementation (AIML-based)
│   └── helpers/             # Helper modules
│       ├── __init__.py
│       ├── actions.py       # UI action definitions
│       ├── callbacks.py     # Event handler callbacks
│       ├── constants.py     # Constants and icon paths
│       └── themes.py        # Theme definitions (50+ themes)
│
├── aiml_files/              # AIML knowledge base for chatbot
│   ├── alice/               # ALICE AIML pattern files (80+ files)
│   │   ├── ai.aiml
│   │   ├── alice.aiml
│   │   ├── astrology.aiml
│   │   ├── biography.aiml
│   │   ├── bot.aiml
│   │   ├── client.aiml
│   │   ├── computers.aiml
│   │   ├── date.aiml
│   │   ├── default.aiml
│   │   ├── emotion.aiml
│   │   ├── food.aiml
│   │   ├── geography.aiml
│   │   ├── gossip.aiml
│   │   ├── history.aiml
│   │   ├── humor.aiml
│   │   ├── inquiry.aiml
│   │   ├── knowledge.aiml
│   │   ├── math.aiml
│   │   ├── movies.aiml
│   │   ├── music.aiml
│   │   ├── personality.aiml
│   │   ├── psychology.aiml
│   │   ├── science.aiml
│   │   ├── sports.aiml
│   │   ├── stories.aiml
│   │   ├── startup.xml
│   │   └── ... (many more AIML files)
│   └── standard/            # Standard AIML pattern files
│       ├── std-65percent.aiml
│       ├── std-atomic.aiml
│       ├── std-brain.aiml
│       ├── std-connect.aiml
│       ├── std-dictionary.aiml
│       ├── std-errors.aiml
│       ├── std-gender.aiml
│       ├── std-geography.aiml
│       ├── std-gossip.aiml
│       ├── std-greetings.aiml
│       ├── std-knowledge.aiml
│       ├── std-personality.aiml
│       ├── std-pickup.aiml
│       ├── std-srai.aiml
│       ├── startup.xml
│       └── ... (more standard patterns)
│
└── assets/                  # Static assets
    ├── bot_brain.brn        # Pre-trained chatbot brain (13.8MB)
    ├── icons/               # UI icons (PNG files)
    │   ├── arrow_forward.png
    │   ├── art.png
    │   ├── battery.png
    │   ├── book.png
    │   ├── brain.png
    │   ├── calendar.png
    │   ├── camera.png
    │   ├── clock.png
    │   ├── display.png
    │   ├── division.png
    │   ├── email.png
    │   ├── floppy_disk.png
    │   ├── gear.png
    │   ├── high_brightness.png
    │   ├── internet.png
    │   ├── lock.png
    │   ├── mag_right.png
    │   ├── maps.png
    │   ├── messages.png
    │   ├── music.png
    │   ├── network.png
    │   ├── robot.png
    │   ├── scissors.png
    │   ├── selfie.png
    │   ├── spiral_note_pad.png
    │   ├── video.png
    │   ├── weather.png
    │   ├── x.png
    │   └── zap.png
    ├── fonts/               # Custom fonts
    └── static/              # Static images
        └── afterlife.png    # Screenshot for README
```

---

## Major Modules

### 1. **Entry Point (`afterlife.py`)**
- **Purpose**: Simple entry point that initializes the application
- **Functionality**: Imports and calls `init_app()` from the application package
- **Lines**: 4

### 2. **Application Initialization (`application/__init__.py`)**
- **Purpose**: Bootstrap the application and initialize main components
- **Key Functions**:
  - `init_app()`: Sets up the Tkinter root window, initializes the chatbot kernel, creates the GUI instance, and applies styles, widgets, and keybindings
- **Dependencies**: `tkinter`, `gc`, NicoleBot, Afterlife GUI, themes
- **Lines**: 31

### 3. **GUI Implementation (`application/gui.py`)**
- **Purpose**: Main GUI class that renders and manages the entire HUD interface
- **Key Components**:
  - **Header**: Displays welcome message and clock
  - **Left Section**: Contains the prompt text area and IEXE (Interactive Execute) widgets for command execution
  - **Right Section**: Contains the chatbot interface and action centre notebook
  - **Side Bar**: Quick access buttons for Windows apps (Clock, Calculator, Calendar, Camera, Cortana, Music, Mail, Maps, Edge, Movies, Notepad, Paint, Photos, Snip & Sketch, Weather, Windows Security)
  - **Status Bar**: Displays system stats (CPU, memory, disk, battery, uptime) and quick access to system settings
  - **Action Centre**: Tabbed interface with:
    - Utilities: Web tools (file converters, photo editors, speed tests, Wikipedia, etc.)
    - System Apps: System tools (System Information, Task Manager, Performance Monitor, Device Manager, Disk Management, Registry Editor, etc.)
    - Health Check: Diagnostic commands (system info, running processes, network stats, DNS, etc.)
- **Key Methods**:
  - `_render_widgets()`: Creates all UI widgets
  - `_render_actions()`: Creates action buttons with icons
  - `_render_menu()`: Creates the menu bar (Socials menu)
  - `apply_position()`: Positions all frames
  - `apply_styles()`: Applies theme styles
  - `init_widgets()`: Initializes and packs widgets
  - `init_keybinds()`: Sets up keyboard shortcuts
  - `_event_handler()`: Central event dispatcher
  - `_update_clock()`: Updates the clock display
  - `_update_stats()`: Updates system statistics
- **Lines**: 496

### 4. **Chatbot (`application/nicole.py`)**
- **Purpose**: Implements "Nicole", the AIML-powered chatbot
- **Technology**: Uses `python-aiml` library for pattern-matching conversational AI
- **Key Functions**:
  - `__init__()`: Initializes AIML kernel, loads pre-trained brain or learns from AIML files, sets bot predicates
  - `respond(stimuli)`: Processes user input and returns bot response
  - `reset_brain()`: Resets the chatbot brain to initial state
- **Brain File**: Pre-trained brain stored in `assets/bot_brain.brn` (13.8MB) for faster startup
- **AIML Knowledge Base**: 80+ AIML files in `aiml_files/alice/` and `aiml_files/standard/` covering various topics (greetings, personality, knowledge, humor, etc.)
- **Lines**: 27

### 5. **Actions Module (`application/helpers/actions.py`)**
- **Purpose**: Defines all UI actions and their configurations
- **Key Data Structures**:
  - `SIDE_BAR_ACTIONS`: List of Windows app launchers (16 apps)
  - `STATUS_BAR_LABELS_LEFT`: System stat labels (brightness, CPU, memory, disk)
  - `STATUS_BAR_LABELS_RIGHT`: System stat labels (battery, uptime)
  - `STATUS_BAR_ACTIONS`: Quick access to system settings (4 actions)
  - `ACTION_CENTRE_ACTIONS`: Tabbed action centre with 3 sections (Utilities, System Apps, Health Check)
  - `MENUS`: Menu bar items (Socials with 12 platforms)
  - `CHATBOT_ACTIONS`: Chatbot interface actions (send, clear)
  - `IEXE_ACTIONS`: Command execution actions (search, execute, wiki)
- **Lines**: 136

### 6. **Callbacks Module (`application/helpers/callbacks.py`)**
- **Purpose**: Implements event handlers for all UI actions
- **Key Functions**:
  - `event_handler_callback(event, query)`: Central dispatcher for:
    - `start_app`: Launch Windows applications using `os.system()`
    - `execute_subprocess`: Run commands and capture output using `subprocess.getoutput()`
    - `open_url`: Open URLs in Microsoft Edge browser
    - `search_query`: Search on DuckDuckGo
    - `fetch_wiki`: Fetch Wikipedia article (with error handling)
  - `pc_stats_callback()`: Gather system statistics using `psutil` (CPU, memory, disk, battery, boot time)
  - `about_dialog_callback()`: Display about dialog
  - `destroy_root_callback(root)`: Handle application exit with confirmation
  - `random_article_callback()`: Fetch random Wikipedia article
- **Dependencies**: `psutil`, `wikipedia`, `webbrowser`, `subprocess`
- **Lines**: 93

### 7. **Constants Module (`application/helpers/constants.py`)**
- **Purpose**: Centralized constants and asset paths
- **Contents**:
  - Welcome messages and status label templates
  - About dialog text
  - Wiki article template
  - Icon file paths (27 icons)
- **Lines**: 64

### 8. **Themes Module (`application/helpers/themes.py`)**
- **Purpose**: Defines 50+ color themes for the application
- **Theme Structure**: Each theme defines colors for:
  - `root`: Background color
  - `fg`: Foreground/text color
  - `secondary`: Secondary background color
  - `primary`: Primary background color
- **Theme Categories**:
  - Light Mode: 3 themes
  - Dark Mode (Low Contrast): 20 themes
  - Dark Mode (High Contrast): 27 themes
- **Popular Themes**: city_lights (default), dracula, monokai, nord, gruvbox, onedark, synthwave, github_dark, tokyonight, cyberpunk
- **Default Font**: Cascadia Mono
- **Lines**: 300

---

## Dependencies

### Python Packages (`requirements.txt`)
- **psutil**: System and process utilities for monitoring CPU, memory, disk, battery
- **requests**: HTTP library (used by wikipedia)
- **getmac**: MAC address retrieval
- **wikipedia**: Wikipedia API for fetching articles
- **python-aiml**: AIML interpreter for the chatbot

### Standard Library
- **tkinter**: GUI framework
- **idlelib.tooltip**: Tooltip support
- **subprocess**: Command execution
- **webbrowser**: URL opening
- **os**: System operations
- **locale**: Locale detection for Wikipedia language

---

## Architecture Flow

1. **Application Launch** (`afterlife.py` → `application/__init__.py`)
   - Initialize Tkinter root window
   - Load theme (default: city_lights)
   - Initialize NicoleBot kernel (load pre-trained brain or learn AIML files)
   - Create Afterlife GUI instance
   - Apply styles, widgets, and keybindings

2. **GUI Rendering** (`application/gui.py`)
   - Render all widgets (header, left section, right section, side bar, status bar)
   - Render action buttons with icons from `actions.py`
   - Render menu bar
   - Position all frames
   - Apply theme styles
   - Initialize keybindings
   - Start clock and stats update loops

3. **Event Handling**
   - User interacts with UI (clicks button, types command, sends chat message)
   - Event routed to `_event_handler()` in GUI
   - Handler calls appropriate callback from `callbacks.py`
   - Callback executes action (launch app, run command, fetch wiki, etc.)
   - Result displayed in UI

4. **Chatbot Interaction**
   - User types message in chat window
   - Message sent to NicoleBot via `respond()`
   - AIML kernel matches pattern and returns response
   - Response displayed in chat window

5. **System Monitoring**
   - Background loop calls `pc_stats_callback()` every second
   - Stats gathered using `psutil`
   - Status bar labels updated with current values

---

## Key Features

1. **System Integration**: Deep integration with Windows through command-line tools and Windows URI schemes
2. **Theme Support**: 50+ customizable themes with different contrast levels
3. **Modular Design**: Clear separation of concerns (GUI, actions, callbacks, themes)
4. **AI Chatbot**: Conversational interface powered by extensive AIML knowledge base
5. **Web Integration**: Direct access to web utilities and Wikipedia
6. **System Diagnostics**: Quick access to system information and health checks
7. **Keyboard Shortcuts**: Efficient workflow through keybindings

---

## Development Notes

- The application is designed for Windows only (uses Windows-specific commands and URI schemes)
- The chatbot brain is pre-trained to reduce startup time (13.8MB file)
- All icons are PNG files stored in `assets/icons/`
- The default theme is "city_lights"
- Browser integration is hardcoded to Microsoft Edge (can be modified in `callbacks.py`)
- The application runs in fullscreen mode covering the entire screen

---

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python afterlife.py
```

---

## Changelog Policy

**IMPORTANT**: Any agent making changes to this repository MUST add an entry to `CHANGELOG.md` grouped by date. Each entry should be a one-liner explaining what was done. See `CHANGELOG.md` for the format.
