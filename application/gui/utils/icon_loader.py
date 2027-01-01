"""
Icon loading and caching utility.
"""
import logging
import threading
from tkinter import PhotoImage
from application.config.settings import Settings

logger = logging.getLogger(__name__)


class IconLoader:
    """Utility for loading and caching icons."""

    def __init__(self):
        self._cache = {}
        self._lock = threading.Lock()

    def load_icon(self, icon_name: str) -> PhotoImage:
        """
        Load an icon from cache or disk.
        Returns PhotoImage object or None on error.
        """
        with self._lock:
            if icon_name in self._cache:
                return self._cache[icon_name]

            try:
                icon_path = Settings.get_icon_path(icon_name)
                image = PhotoImage(file=icon_path)
                self._cache[icon_name] = image
                return image
            except Exception as e:
                logger.error(f"Error loading icon '{icon_name}': {str(e)}")
                return None

    def preload_icons(self, icon_names: list):
        """
        Preload multiple icons into cache.
        Returns immediately; loading happens in background.
        """
        def _preload():
            for icon_name in icon_names:
                try:
                    self.load_icon(icon_name)
                except Exception as e:
                    logger.error(f"Error preloading icon '{icon_name}': {str(e)}")

        thread = threading.Thread(target=_preload, daemon=True)
        thread.start()
        return thread

    def clear_cache(self):
        """Clear the icon cache."""
        with self._lock:
            self._cache.clear()
            logger.info("Icon cache cleared")

    def get_cache_size(self):
        """Get the number of cached icons."""
        with self._lock:
            return len(self._cache)
