"""
Wikipedia API service for fetching articles.
"""
import locale
import logging
import threading
import urllib3
import warnings
import wikipedia
from application.config.settings import Settings

# Configure warnings to go to logger instead of stdout
logging.captureWarnings(True)
logger = logging.getLogger(__name__)

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class WikiService:
    """Service for interacting with Wikipedia API."""

    def __init__(self):
        self._lang_code = Settings.WIKI_LANGUAGE
        if self._lang_code is None:
            try:
                self._lang_code = locale.getdefaultlocale()[0].split('_')[0]
            except Exception:
                self._lang_code = 'en'
        wikipedia.set_lang(self._lang_code)
        # Disable SSL verification for Wikipedia API
        wikipedia.set_rate_limiting(False)
        # Disable SSL verification by modifying the wikipedia API session
        try:
            if hasattr(wikipedia, 'api') and hasattr(wikipedia.api, 'API'):
                wikipedia.api.API.session.verify = False
            logger.info(f"WikiService initialized with language: {self._lang_code} (SSL verification disabled)")
        except Exception as e:
            logger.warning(f"Could not disable SSL verification: {str(e)}")
            logger.info(f"WikiService initialized with language: {self._lang_code}")

    def fetch_article(self, query: str):
        """
        Fetch a Wikipedia article by title.
        Returns tuple of (article_data, error_occurred).
        """
        try:
            wikipedia.set_lang(self._lang_code)
            page = wikipedia.page(query)
            logger.info(f"Successfully fetched article: {query}")
            return {
                "title": page.title,
                "url": page.url,
                "summary": page.summary,
            }, False
        except Exception as e:
            logger.error(f"Error fetching article '{query}': {str(e)}")
            return {
                "title": "Oops... Something went wrong.",
                "url": f"https://{self._lang_code}.wikipedia.org/wiki/{query}",
                "summary": f"Error occurred in fetching the article: {str(e)}",
            }, True

    def fetch_random_article(self):
        """Fetch a random Wikipedia article title."""
        try:
            article = wikipedia.random(1)
            logger.info(f"Successfully fetched random article: {article}")
            return article
        except Exception as e:
            logger.error(f"Error fetching random article: {str(e)}")
            return None

    def fetch_random_article_async(self, callback):
        """
        Fetch a random Wikipedia article asynchronously.
        The callback will be called with the article title when complete.
        """
        def _fetch():
            article = self.fetch_random_article()
            callback(article)

        thread = threading.Thread(target=_fetch, daemon=True)
        thread.start()
        return thread

    def fetch_article_async(self, query: str, callback):
        """
        Fetch a Wikipedia article asynchronously.
        The callback will be called with (article_data, error_occurred) when complete.
        """
        def _fetch():
            article, error = self.fetch_article(query)
            callback(article, error)

        thread = threading.Thread(target=_fetch, daemon=True)
        thread.start()
        return thread
