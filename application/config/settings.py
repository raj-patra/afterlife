"""
Configuration management for Afterlife application.
"""
import os
from pathlib import Path


class Settings:
    """Application settings and configuration."""

    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    ASSETS_DIR = PROJECT_ROOT / "assets"
    ICONS_DIR = ASSETS_DIR / "icons"
    FONTS_DIR = ASSETS_DIR / "fonts"
    STATIC_DIR = ASSETS_DIR / "static"

    # Bot configuration
    BOT_BRAIN_FILE = ASSETS_DIR / "bot_brain.brn"
    BOT_STARTUP_FILE = PROJECT_ROOT / "startup.xml"
    AIML_FILES_DIR = PROJECT_ROOT / "aiml_files"

    # Theme settings
    DEFAULT_THEME = "city_lights"
    DEFAULT_FONT = "Cascadia Mono"

    # UI settings
    WINDOW_BORDER = 5
    SIDEBAR_BORDER = 7
    STATUS_BAR_UPDATE_INTERVAL = 10000  # 10 seconds in milliseconds

    # Browser settings
    DEFAULT_BROWSER = "edge"
    EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    CHROME_PATH = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

    # Wikipedia settings
    WIKI_LANGUAGE = None  # None means auto-detect from locale

    # Chatbot settings
    BOT_NAME = "Nicole"
    BOT_DEFAULT_USER_NAME = "Stranger"

    @classmethod
    def get_icon_path(cls, icon_name: str) -> str:
        """Get full path to an icon file."""
        icon_path = cls.ICONS_DIR / icon_name
        if not icon_path.exists():
            raise FileNotFoundError(f"Icon not found: {icon_path}")
        return str(icon_path)

    @classmethod
    def get_asset_path(cls, asset_name: str, subdirectory: str = "") -> str:
        """Get full path to an asset file."""
        if subdirectory:
            asset_path = cls.ASSETS_DIR / subdirectory / asset_name
        else:
            asset_path = cls.ASSETS_DIR / asset_name
        if not asset_path.exists():
            raise FileNotFoundError(f"Asset not found: {asset_path}")
        return str(asset_path)
