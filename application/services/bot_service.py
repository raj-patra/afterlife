"""
Bot service for managing Nicole chatbot initialization.
"""
import aiml
import logging
import os
import threading
from application.config.settings import Settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='afterlife.log'
)
logger = logging.getLogger(__name__)


class BotService:
    """Service for managing the Nicole chatbot."""

    def __init__(self):
        self._bot = None
        self._initialized = False
        self._lock = threading.Lock()

    def initialize_bot(self):
        """
        Initialize the AIML bot synchronously.
        Returns the bot instance or None if initialization fails.
        """
        try:
            with self._lock:
                if self._bot is not None:
                    return self._bot

                logger.info("Initializing Nicole bot...")
                kernel = aiml.Kernel()
                kernel.verbose(0)
                kernel.setBotPredicate("name", Settings.BOT_NAME)

                # Load/Learn Brain file
                if os.path.isfile(Settings.BOT_BRAIN_FILE):
                    logger.info(f"Loading bot brain from {Settings.BOT_BRAIN_FILE}")
                    kernel.bootstrap(brainFile=str(Settings.BOT_BRAIN_FILE))
                else:
                    logger.info(f"Learning AIML files from {Settings.BOT_STARTUP_FILE}")
                    kernel.bootstrap(
                        learnFiles=str(Settings.BOT_STARTUP_FILE),
                        commands="LOAD AIML B"
                    )
                    logger.info(f"Saving bot brain to {Settings.BOT_BRAIN_FILE}")
                    kernel.saveBrain(str(Settings.BOT_BRAIN_FILE))

                kernel.setPredicate("name", Settings.BOT_DEFAULT_USER_NAME)

                self._bot = kernel
                self._initialized = True
                logger.info("Nicole bot initialized successfully")
                return self._bot

        except Exception as e:
            logger.error(f"Failed to initialize bot: {str(e)}")
            return None

    def initialize_bot_async(self, callback):
        """
        Initialize the AIML bot asynchronously.
        The callback will be called with the bot instance (or None on failure) when complete.
        """
        def _initialize():
            bot = self.initialize_bot()
            callback(bot)

        thread = threading.Thread(target=_initialize, daemon=True)
        thread.start()
        return thread

    def get_bot(self):
        """Get the bot instance. Returns None if not initialized."""
        return self._bot

    def is_initialized(self):
        """Check if the bot has been initialized."""
        return self._initialized

    def respond(self, stimuli: str):
        """Get bot response to stimuli. Returns None if bot not initialized."""
        try:
            if self._bot is None:
                logger.warning("Bot not initialized, cannot respond")
                return None
            return self._bot.respond(stimuli)
        except Exception as e:
            logger.error(f"Error getting bot response: {str(e)}")
            return "I'm sorry, I encountered an error processing your message."

    def reset_brain(self):
        """Reset the bot brain to initial state."""
        try:
            if self._bot is not None:
                logger.info("Resetting bot brain")
                return self._bot.resetBrain()
            return None
        except Exception as e:
            logger.error(f"Error resetting bot brain: {str(e)}")
            return None
