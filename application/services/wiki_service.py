"""
Wikipedia API service for fetching articles.
"""
import locale
import logging
import os
import ssl
import sys
import threading
import urllib3
import warnings

# Monkey-patch requests to disable SSL verification BEFORE importing wikipedia
import requests
from urllib3.exceptions import InsecureRequestWarning

# Store original merge_environment_settings
old_merge_environment_settings = requests.Session.merge_environment_settings

def patched_merge_environment_settings(self, url, proxies, stream, verify, cert):
    """Patched version that always sets verify=False"""
    settings = old_merge_environment_settings(self, url, proxies, stream, verify, cert)
    settings['verify'] = False
    return settings

# Apply the patch
requests.Session.merge_environment_settings = patched_merge_environment_settings

# Disable SSL warnings
urllib3.disable_warnings(InsecureRequestWarning)

# Also set global SSL context
ssl._create_default_https_context = ssl._create_unverified_context
ssl._create_unverified_context = ssl._create_unverified_context
os.environ['PYTHONHTTPSVERIFY'] = '0'

import wikipedia
from application.config.settings import Settings

# Configure warnings to go to logger instead of stdout
logging.captureWarnings(True)
logger = logging.getLogger(__name__)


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
        wikipedia.set_rate_limiting(False)
        logger.info(f"WikiService initialized with language: {self._lang_code} (SSL verification disabled)")

    def fetch_article(self, query: str):
        """
        Fetch a Wikipedia article by title.
        Returns tuple of (article_data, error_occurred).
        """
        # Validate query is not empty
        if not query or not query.strip():
            logger.warning("Attempted to fetch article with empty query")
            return {
                "title": "Empty Query",
                "url": "",
                "summary": "Please enter a search term to fetch a Wikipedia article.",
            }, True

        try:
            wikipedia.set_lang(self._lang_code)
            page = wikipedia.page(query)
            logger.info(f"Successfully fetched article: {query}")
            return {
                "title": page.title,
                "url": page.url,
                "summary": page.summary,
            }, False
        except ssl.SSLError as e:
            logger.warning(f"SSL error fetching article '{query}': {str(e)}")
            return {
                "title": "SSL Error",
                "url": f"https://{self._lang_code}.wikipedia.org/wiki/{query}",
                "summary": "Could not fetch article due to SSL certificate verification error. This may be due to network/proxy settings enforcing SSL verification.",
            }, True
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
        except ssl.SSLError as e:
            logger.warning(f"SSL error fetching random article: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error fetching random article: {str(e)}")
            return None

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
