"""
System monitoring service for gathering system statistics.
"""
import logging
import threading
import time
import psutil
from application.config.settings import Settings

logger = logging.getLogger(__name__)


class SystemMonitor:
    """Service for monitoring system statistics."""

    def __init__(self):
        self._stats = {}
        self._lock = threading.Lock()
        self._running = False
        self._thread = None
        self._callbacks = []

    def get_stats(self):
        """Get current system statistics synchronously."""
        try:
            cpu = psutil.cpu_percent()
            virtual_memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            battery = psutil.sensors_battery()

            return {
                "cpu_usage": cpu,
                "virtual_memory_used": round(virtual_memory.used / 1e9, 1),
                "virtual_memory_total": round(virtual_memory.total / 1e9, 1),
                "virtual_memory_percent": virtual_memory.percent,
                "disk_used": round(disk.used / 1e12, 1),
                "disk_total": round(disk.total / 1e12, 1),
                "disk_percent": disk.percent,
                "battery_usage": battery.percent if battery else 0,
                "battery_plugged": battery.power_plugged if battery else False,
                "boot_time": psutil.boot_time(),
            }
        except Exception as e:
            logger.error(f"Error getting system stats: {str(e)}")
            # Return default values on error
            return {
                "cpu_usage": 0,
                "virtual_memory_used": 0,
                "virtual_memory_total": 0,
                "virtual_memory_percent": 0,
                "disk_used": 0,
                "disk_total": 0,
                "disk_percent": 0,
                "battery_usage": 0,
                "battery_plugged": False,
                "boot_time": 0,
            }

    def start_monitoring(self, interval_ms=None):
        """
        Start monitoring system stats in background thread.
        interval_ms: Update interval in milliseconds (default from settings)
        """
        if self._running:
            logger.warning("System monitor is already running")
            return

        interval = (interval_ms or Settings.STATUS_BAR_UPDATE_INTERVAL) / 1000
        self._running = True
        logger.info(f"Starting system monitor with {interval}s interval")

        def _monitor():
            while self._running:
                try:
                    stats = self.get_stats()
                    with self._lock:
                        self._stats = stats
                    # Notify callbacks
                    for callback in self._callbacks:
                        try:
                            callback(stats)
                        except Exception as e:
                            logger.error(f"Error in stats callback: {str(e)}")
                except Exception as e:
                    logger.error(f"Error in monitoring loop: {str(e)}")
                time.sleep(interval)

        self._thread = threading.Thread(target=_monitor, daemon=True)
        self._thread.start()

    def stop_monitoring(self):
        """Stop monitoring system stats."""
        if not self._running:
            return

        logger.info("Stopping system monitor")
        self._running = False
        if self._thread:
            self._thread.join(timeout=1.0)

    def get_cached_stats(self):
        """Get the most recent cached stats."""
        with self._lock:
            return self._stats.copy()

    def add_callback(self, callback):
        """Add a callback to be called when stats are updated."""
        self._callbacks.append(callback)

    def remove_callback(self, callback):
        """Remove a callback."""
        if callback in self._callbacks:
            self._callbacks.remove(callback)
