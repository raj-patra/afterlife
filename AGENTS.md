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
│   ├── gui/                 # GUI components and orchestration
│   │   ├── __init__.py
│   │   ├── main_window.py   # Main window orchestration (408 lines)
│   │   ├── components/      # Individual UI components
│   │   │   ├── __init__.py
│   │   │   ├── header.py    # Header component (welcome message, clock)
│   │   │   ├── sidebar.py   # Sidebar component (quick app access)
│   │   │   ├── status_bar.py # Status bar component (system stats)
│   │   │   ├── chatbot.py   # Chatbot component (Nicole)
│   │   │   ├── action_centre.py # Action centre notebook
│   │   │   └── command_panel.py # Command execution panel
│   │   ├── styles/          # Theme management
│   │   │   ├── __init__.py
│   │   │   └── theme_manager.py # Theme application logic
│   │   └── utils/           # Utilities
│   │       ├── __init__.py
│   │       └── icon_loader.py # Icon loading and caching
│   ├── services/            # Business logic services
│   │   ├── __init__.py
│   │   ├── bot_service.py   # Bot initialization wrapper (async)
│   │   ├── wiki_service.py  # Wikipedia API wrapper (async)
│   │   └── system_monitor.py # System stats monitoring (background thread)
│   ├── config/              # Configuration management
│   │   ├── __init__.py
│   │   └── settings.py      # Centralized settings and paths
│   ├── helpers/             # Helper modules (legacy)
│   │   ├── __init__.py
│   │   ├── actions.py       # UI action definitions
│   │   ├── callbacks.py     # Event handler callbacks
│   │   ├── constants.py     # Constants and icon names
│   │   └── themes.py        # Theme definitions (50+ themes)
│   └── nicole.py            # Chatbot implementation (AIML-based, legacy)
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
  - `init_app()`: Sets up the Tkinter root window, creates the GUI instance, and applies styles, widgets, and keybindings
- **Dependencies**: `tkinter`, `gc`, Afterlife GUI, themes, Settings
- **Lines**: 34

### 3. **Configuration Management (`application/config/settings.py`)**
- **Purpose**: Centralized configuration and asset path management
- **Key Features**:
  - Centralized path management (assets, icons, fonts, static)
  - Bot configuration (brain file, startup file, AIML directory)
  - Theme settings (default theme, default font)
  - UI settings (window border, sidebar border, status bar update interval)
  - Browser settings (default browser, paths to Edge and Chrome)
- **Key Methods**:
  - `get_icon_path()`: Get full path to an icon file
  - `get_asset_path()`: Get full path to an asset file
- **Lines**: 61

### 4. **Services Layer**
#### 4.1 **Bot Service (`application/services/bot_service.py`)**
- **Purpose**: Async bot initialization and management
- **Key Features**:
  - Async bot initialization (non-blocking)
  - Thread-safe bot access
  - Comprehensive error handling and logging
- **Key Methods**:
  - `initialize_bot()`: Synchronous bot initialization
  - `initialize_bot_async()`: Asynchronous bot initialization with callback
  - `respond()`: Get bot response to stimuli
  - `reset_brain()`: Reset bot brain to initial state
- **Lines**: 107

#### 4.2 **Wiki Service (`application/services/wiki_service.py`)**
- **Purpose**: Async Wikipedia API interactions
- **Key Features**:
  - Async article fetching
  - Random article fetching
  - Error handling and logging
  - Automatic language detection
- **Key Methods**:
  - `fetch_article()`: Fetch article by title
  - `fetch_random_article()`: Fetch random article title
  - `fetch_random_article_async()`: Async random article fetch
  - `fetch_article_async()`: Async article fetch
- **Lines**: 82

#### 4.3 **System Monitor (`application/services/system_monitor.py`)**
- **Purpose**: Background system statistics monitoring
- **Key Features**:
  - Background thread monitoring (10s interval)
  - Callback-based updates
  - Thread-safe stats access
  - Error handling and logging
- **Key Methods**:
  - `get_stats()`: Get current system stats
  - `start_monitoring()`: Start background monitoring
  - `stop_monitoring()`: Stop background monitoring
  - `get_cached_stats()`: Get most recent cached stats
  - `add_callback()`: Register update callback
- **Lines**: 113

### 5. **GUI Components**
#### 5.1 **Main Window (`application/gui/main_window.py`)**
- **Purpose**: Orchestrates all GUI components and services
- **Key Features**:
  - Component orchestration
  - Event handling
  - Async initialization coordination
  - Loading state management
- **Key Methods**:
  - `_init_components()`: Initialize all UI components
  - `init_widgets()`: Initialize widget content and start async operations
  - `_start_async_initialization()`: Start bot and wiki async initialization
  - `_on_bot_ready()`: Callback when bot is ready
  - `_on_random_article()`: Callback when random article is fetched
  - `_on_stats_update()`: Callback when system stats are updated
  - `_event_handler()`: Central event dispatcher
  - `_render_menu()`: Render menu bar
  - `cleanup()`: Cleanup resources before closing
- **Lines**: 408

#### 5.2 **Header Component (`application/gui/components/header.py`)**
- **Purpose**: Displays welcome message and clock
- **Lines**: 49

#### 5.3 **Sidebar Component (`application/gui/components/sidebar.py`)**
- **Purpose**: Quick access buttons for Windows apps
- **Lines**: 43

#### 5.4 **Status Bar Component (`application/gui/components/status_bar.py`)**
- **Purpose**: Displays system stats and quick actions
- **Lines**: 92

#### 5.5 **Chatbot Component (`application/gui/components/chatbot.py`)**
- **Purpose**: Nicole chatbot interface
- **Key Features**:
  - Chat message display
  - Input field
  - Loading state messages
  - Clear chat functionality
- **Lines**: 121

#### 5.6 **Action Centre Component (`application/gui/components/action_centre.py`)**
- **Purpose**: Tabbed interface for utilities and system apps
- **Lines**: 57

#### 5.7 **Command Panel Component (`application/gui/components/command_panel.py`)**
- **Purpose**: Command execution and wiki article display
- **Lines**: 100

### 6. **GUI Utilities**
#### 6.1 **Theme Manager (`application/gui/styles/theme_manager.py`)**
- **Purpose**: Theme application and management
- **Key Features**:
  - Theme application to ttk widgets
  - Theme dictionary generation
  - Random theme selection
- **Lines**: 105

#### 6.2 **Icon Loader (`application/gui/utils/icon_loader.py`)**
- **Purpose**: Icon loading and caching
- **Key Features**:
  - Icon caching for performance
  - Async preloading
  - Error handling
- **Lines**: 62

### 7. **Legacy Modules (Still Used)**
#### 7.1 **Actions Module (`application/helpers/actions.py`)**
- **Purpose**: Defines all UI actions and their configurations
- **Lines**: 136

#### 7.2 **Callbacks Module (`application/helpers/callbacks.py`)**
- **Purpose**: Implements event handlers for basic UI actions
- **Lines**: 25

#### 7.3 **Constants Module (`application/helpers/constants.py`)**
- **Purpose**: Centralized constants and icon names
- **Lines**: 65

#### 7.4 **Themes Module (`application/helpers/themes.py`)**
- **Purpose**: Defines 50+ color themes for the application
- **Lines**: 300

#### 7.5 **Nicole Bot (`application/nicole.py`)**
- **Purpose**: Legacy AIML-powered chatbot (now wrapped by BotService)
- **Lines**: 27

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
   - Load theme (default: city_lights) via ThemeManager
   - Create Afterlife GUI instance
   - Apply styles, widgets, and keybindings
   - **UI loads immediately (non-blocking)**

2. **Async Initialization** (happens after UI load)
   - **Bot Initialization**: BotService initializes NicoleBot in background thread
     - Loads pre-trained brain or learns AIML files
     - Shows "Nicole is initializing..." in chat window
     - Shows "Nicole is ready to chat!" when complete
   - **Wikipedia Fetch**: WikiService fetches random article in background thread
     - Shows "Loading random article..." in command panel
     - Displays article when fetch completes
     - Falls back to systeminfo if fetch fails

3. **GUI Rendering** (`application/gui/main_window.py`)
   - Create all components (header, sidebar, status bar, chatbot, action centre, command panel)
   - Render widgets using component classes
   - Position all frames
   - Apply theme styles via ThemeManager
   - Initialize keybindings
   - Start clock update loop (1 second interval)
   - Start system monitoring via SystemMonitor (10 second interval)

4. **System Monitoring** (background thread)
   - SystemMonitor runs in background thread
   - Gathers stats using `psutil` every 10 seconds
   - Updates status bar via callback
   - Thread-safe stats access via get_cached_stats()

5. **Event Handling**
   - User interacts with UI (clicks button, types command, sends chat message)
   - Event routed to `_event_handler()` in main_window.py
   - Handler calls appropriate service or callback
   - Result displayed in UI

6. **Chatbot Interaction**
   - User types message in chat window
   - Message sent to BotService via `respond()`
   - BotService delegates to NicoleBot AIML kernel
   - Response displayed in chat window
   - If bot not ready, shows initialization message

7. **Wikipedia Interaction**
   - User requests article via command panel
   - Request sent to WikiService
   - WikiService fetches article asynchronously
   - Article displayed in command panel when complete

8. **Application Shutdown**
   - User closes window
   - cleanup() method called
   - SystemMonitor stopped
   - Resources released
   - Application exits

---

## Key Features

1. **System Integration**: Deep integration with Windows through command-line tools and Windows URI schemes
2. **Theme Support**: 50+ customizable themes with different contrast levels
3. **Modular Design**: Clear separation of concerns (components, services, config, utils)
4. **AI Chatbot**: Conversational interface powered by extensive AIML knowledge base
5. **Web Integration**: Direct access to web utilities and Wikipedia
6. **System Diagnostics**: Quick access to system information and health checks
7. **Keyboard Shortcuts**: Efficient workflow through keybindings
8. **Performance Optimizations**:
   - **Async Bot Initialization**: Bot loads in background, UI loads immediately
   - **Async Wikipedia Fetch**: Random article fetched after UI load, non-blocking
   - **Background System Monitoring**: Stats collected in background thread (10s interval)
   - **Icon Caching**: Icons cached for faster subsequent loads
   - **Error Handling**: Comprehensive error handling and logging throughout
9. **Loading States**: Visual feedback during async operations
10. **Configuration Management**: Centralized settings and asset path management

---

## Development Notes

- The application is designed for Windows only (uses Windows-specific commands and URI schemes)
- The chatbot brain is pre-trained to reduce startup time (13.8MB file)
- All icons are PNG files stored in `assets/icons/`
- The default theme is "city_lights"
- Browser integration is configured in Settings (defaults to Microsoft Edge)
- The application runs in fullscreen mode covering the entire screen
- **Performance**: UI loads within 1 second; bot and wiki initialize in background
- **Logging**: Application logs to `afterlife.log` for debugging
- **Threading**: Uses daemon threads for async operations (clean shutdown)
- **Error Handling**: All services have comprehensive error handling and logging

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
