# Changelog

All notable changes to this project will be documented in this file.

## IMPORTANT RULE FOR AGENTS

**Any agent making changes to this repository MUST add an entry to this CHANGELOG.md file grouped by date. Each entry should be a one-liner explaining what was done.**

**Format:**
```markdown
## YYYY-MM-DD
- [One-liner description of change]
- [Another one-liner description of change]
```

**IMPORTANT: Latest changes should go on top (reverse chronological order). Every new date should be added at the top of the file.**

---

## 2027-01-01
- Fixed status bar theme label to update immediately when theme is changed via menu or shortcut
- Replaced Cortana with Microsoft Copilot using ms-copilot: URI scheme
- Updated Clock command to use shell:AppsFolder method (ms-clock: URI unreliable in Windows 11)
- Commented out Cortana sidebar action (deprecated and removed in Windows 11 build 25967, October 2023)
- Updated Paint command to use ms-paint: URI for new Windows 11 Paint app
- Added input validation to command panel to disable action buttons when entry is empty
- Added query validation in event handler and wiki service to prevent empty query errors
- Successfully bypassed SSL verification in Wikipedia service using requests.Session.merge_environment_settings patch
- Updated WIKI template in constants.py (user change: removed "Here's your article..." line)
- Updated "Root Folder" label to "Home Folder" in ACTION_CENTRE_ACTIONS (user change)
- Added graceful SSL error handling in Wikipedia service to fall back when SSL verification fails
- Fixed SSL verification in Wikipedia service using global ssl._create_default_https_context override
- Disabled SSL verification in Wikipedia service and configured warnings to log instead of stdout
- Updated CHANGELOG format to reverse chronological order with new rule documentation
- Created AGENTS.md with comprehensive project documentation, file structure, and module descriptions
- Created CHANGELOG.md with agent contribution policy
- Implemented comprehensive performance optimization and refactoring (Phase 1-3)
- Created new directory structure: gui/components, gui/styles, gui/utils, services, config
- Created settings.py for centralized configuration management
- Created bot_service.py for async bot initialization with error handling and logging
- Created wiki_service.py for async Wikipedia API calls with error handling and logging
- Created system_monitor.py for background system stats monitoring with 10s interval
- Created icon_loader.py for icon loading and caching with error handling
- Created theme_manager.py for theme application logic
- Extracted header component from monolithic gui.py
- Extracted sidebar component from monolithic gui.py
- Extracted status_bar component from monolithic gui.py
- Extracted chatbot component from monolithic gui.py
- Extracted action_centre component from monolithic gui.py
- Extracted command_panel component from monolithic gui.py
- Created main_window.py to orchestrate all components with loading states
- Updated __init__.py to use new modular structure
- Added comprehensive error handling and logging to all services
- Implemented async Wikipedia random article fetch on startup (non-blocking)
- Implemented async bot initialization on startup (non-blocking)
- Added loading indicators for bot and wiki initialization
- Moved system stats collection to background thread with 10s update interval
- Updated constants.py to use icon names instead of full paths
- Updated callbacks.py to use settings for browser paths and removed deprecated functions
- Added cleanup method for proper resource shutdown on application exit
- Fixed missing ttk import in main_window.py
- Fixed missing NORMAL constant import in chatbot.py and command_panel.py
- Updated .gitignore to ignore Python cache files (*.pyc, __pycache__) and log files
- Removed all __pycache__ folders from repository
- Committed all refactoring changes to git
