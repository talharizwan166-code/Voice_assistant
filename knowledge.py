"""
Knowledge Base Module

Provides general knowledge functionality using Wikipedia.
Answers questions about topics, people, concepts, etc.
"""

import logging
from typing import Optional
from config import (
    DEBUG_MODE,
    ENABLE_LOGGING,
    ENABLE_KNOWLEDGE_BASE
)

try:
    import wikipedia
    WIKIPEDIA_AVAILABLE = True
except ImportError:
    WIKIPEDIA_AVAILABLE = False

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


class KnowledgeBase:
    """Provides general knowledge answers using Wikipedia."""

    def __init__(self):
        """Initialize the knowledge base."""
        if WIKIPEDIA_AVAILABLE:
            wikipedia.set_lang("en")

        self.available = WIKIPEDIA_AVAILABLE

        if DEBUG_MODE:
            status = "available" if WIKIPEDIA_AVAILABLE else "unavailable"
            logger.info(f"Knowledge Base initialized (Wikipedia: {status})")

    def search(self, query: str, max_results: int = 1) -> list:
        """
        Search Wikipedia for a query.

        Args:
            query (str): The search query
            max_results (int): Maximum results to return

        Returns:
            list: List of search results
        """
        if not ENABLE_KNOWLEDGE_BASE:
            logger.warning("Knowledge base feature is disabled")
            return []

        if not WIKIPEDIA_AVAILABLE:
            logger.error("Wikipedia not available")
            return []

        try:
            results = wikipedia.search(query, results=max_results)
            logger.info(f"Found {len(results)} results for '{query}'")
            return results

        except Exception as e:
            logger.error(f"Error searching Wikipedia: {e}")
            return []

    def get_summary(self, query: str, sentences: int = 3) -> Optional[str]:
        """
        Get a summary of a Wikipedia article.

        Args:
            query (str): The topic to summarize
            sentences (int): Number of sentences in summary

        Returns:
            Optional[str]: Summary text or None if not found
        """
        if not ENABLE_KNOWLEDGE_BASE:
            return None

        if not WIKIPEDIA_AVAILABLE:
            logger.error("Wikipedia not available")
            return None

        try:
            # Try to get summary directly
            summary = wikipedia.summary(query, sentences=sentences)
            logger.info(f"Retrieved summary for '{query}'")
            return summary

        except wikipedia.exceptions.DisambiguationError as e:
            # Multiple matches - try first option
            logger.warning(f"Disambiguation error for '{query}', trying first option")
            try:
                if e.options:
                    summary = wikipedia.summary(e.options[0], sentences=sentences)
                    return summary
            except Exception:
                pass

            return None

        except wikipedia.exceptions.PageError:
            # Page not found
            logger.warning(f"Wikipedia page not found for '{query}'")
            return None

        except Exception as e:
            logger.error(f"Error getting summary: {e}")
            return None

    def get_full_content(self, query: str) -> Optional[str]:
        """
        Get the full content of a Wikipedia article.

        Args:
            query (str): The topic

        Returns:
            Optional[str]: Full article content or None if not found
        """
        if not ENABLE_KNOWLEDGE_BASE or not WIKIPEDIA_AVAILABLE:
            return None

        try:
            page = wikipedia.page(query)
            logger.info(f"Retrieved full content for '{query}'")
            return page.content

        except Exception as e:
            logger.warning(f"Could not retrieve full content: {e}")
            return None

    def answer_question(self, question: str) -> Optional[str]:
        """
        Answer a question by searching Wikipedia and returning a summary.

        Args:
            question (str): The question to answer

        Returns:
            Optional[str]: Answer text or None if not found
        """
        if not ENABLE_KNOWLEDGE_BASE:
            return None

        try:
            # Extract key terms from question
            # Remove common question words
            cleaned = question.lower()
            for word in ['who is', 'what is', 'where is', 'when is',
                        'why is', 'how is', 'who was', 'what was']:
                cleaned = cleaned.replace(word, '').strip()

            # Try to get summary
            summary = self.get_summary(cleaned, sentences=2)

            if summary:
                logger.info(f"Answered question: {question}")
                return summary

            return None

        except Exception as e:
            logger.error(f"Error answering question: {e}")
            return None

    def get_page_url(self, query: str) -> Optional[str]:
        """
        Get the Wikipedia URL for a topic.

        Args:
            query (str): The topic

        Returns:
            Optional[str]: Wikipedia URL or None if not found
        """
        if not ENABLE_KNOWLEDGE_BASE or not WIKIPEDIA_AVAILABLE:
            return None

        try:
            page = wikipedia.page(query)
            logger.info(f"Retrieved URL for '{query}'")
            return page.url

        except Exception as e:
            logger.warning(f"Could not retrieve URL: {e}")
            return None

    def is_available(self) -> bool:
        """
        Check if Wikipedia knowledge base is available.

        Returns:
            bool: True if available, False otherwise
        """
        return self.available


def create_knowledge_base() -> KnowledgeBase:
    """
    Factory function to create a knowledge base instance.

    Returns:
        KnowledgeBase: Configured knowledge base instance
    """
    return KnowledgeBase()
