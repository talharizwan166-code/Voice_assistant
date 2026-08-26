"""
NLP Intent Recognition Module

Uses either NLTK or Transformers to recognize user intent from natural language
commands beyond simple keyword matching.
"""

import re
import logging
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

try:
    import nltk
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    NLP_AVAILABLE = True
except ImportError:
    NLP_AVAILABLE = False

from config import NLP_ENGINE, CONFIDENCE_THRESHOLD, DEBUG_MODE, ENABLE_LOGGING

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


class Intent(Enum):
    """Enum of possible intents the assistant can recognize."""
    GREETING = "greeting"
    GOODBYE = "goodbye"
    TIME = "time"
    DATE = "date"
    SEARCH = "search"
    WEATHER = "weather"
    EMAIL = "email"
    REMINDER = "reminder"
    KNOWLEDGE = "knowledge"
    CUSTOM_COMMAND = "custom_command"
    HELP = "help"
    UNRECOGNIZED = "unrecognized"


@dataclass
class IntentResult:
    """Result of intent recognition."""
    intent: Intent
    confidence: float
    entities: Dict[str, str]
    raw_text: str


class IntentRecognizer:
    """NLP-based intent recognition engine."""

    def __init__(self):
        """Initialize the intent recognizer."""
        self.intent_patterns = self._compile_patterns()
        self.stop_words = set(stopwords.words('english')) if NLP_AVAILABLE else set()
        self.engine = NLP_ENGINE if NLP_AVAILABLE else 'keyword'
        self.custom_commands = {}

        if DEBUG_MODE:
            logger.info(f"Intent Recognizer initialized (Engine: {self.engine})")
        else:
            logger.info(f"Intent Recognizer initialized")

    def _compile_patterns(self) -> Dict[Intent, List[Tuple[str, float]]]:
        """
        Compile regex patterns for intent matching.

        Returns:
            Dict[Intent, List[Tuple[str, float]]]: Patterns mapped to intents with confidence scores
        """
        patterns = {
            Intent.GREETING: [
                (r'\b(hello|hi|hey|greetings|good morning|good evening|good afternoon)\b', 0.9),
                (r'\bhow are you\??\b', 0.85),
                (r'\bwhat\'s up\??\b', 0.8),
            ],
            Intent.GOODBYE: [
                (r'\b(bye|goodbye|see you|later|adios|farewell)\b', 0.95),
                (r'\b(i\'m leaving|i\'m going|exit|quit)\b', 0.9),
            ],
            Intent.TIME: [
                (r'\b(what time|current time|time now|clock)\b', 0.9),
                (r'\b(current hour and minute)\b', 0.85),
            ],
            Intent.DATE: [
                (r'\b(what date|today\'s date|current date|date today)\b', 0.95),
                (r'\b(what day is it)\b', 0.9),
            ],
            Intent.SEARCH: [
                (r'\b(search|find|look up|google)\b', 0.85),
                (r'\b(who is|what is|tell me about)\b', 0.8),
            ],
            Intent.WEATHER: [
                (r'\b(what (weather|temperature|forecast)|current weather|is it going to rain)\b', 0.9),
                (r'\b(temperature|humidity|weather today)\b', 0.85),
            ],
            Intent.EMAIL: [
                (r'\b(send|write|compose|draft) (an )?email\b', 0.9),
                (r'\b(email to|send email to)\b', 0.85),
            ],
            Intent.REMINDER: [
                (r'\b(remind|set reminder|alert|notify)\b', 0.9),
                (r'\b(remind me to|set a reminder for)\b', 0.85),
            ],
            Intent.KNOWLEDGE: [
                (r'\b(who (invented|created|discovered)|what is|define|explain)\b', 0.85),
                (r'\b(meaning of|definition of)\b', 0.8),
            ],
            Intent.HELP: [
                (r'\b(help|assist|what can you do|capabilities)\b', 0.95),
                (r'\b(command|commands)\b', 0.85),
            ],
        }
        return patterns

    def recognize(self, text: str) -> IntentResult:
        """
        Recognize intent from natural language text.

        Args:
            text (str): User's spoken command

        Returns:
            IntentResult: Result containing intent, confidence, and entities
        """
        if not text:
            return IntentResult(
                intent=Intent.UNRECOGNIZED,
                confidence=0.0,
                entities={},
                raw_text=""
            )

        text_lower = text.lower().strip()

        # Try NLP-based recognition first if available
        if self.engine == 'nltk' and NLP_AVAILABLE:
            result = self._recognize_with_nltk(text_lower)
            if result.confidence >= CONFIDENCE_THRESHOLD:
                return result

        # Fall back to pattern matching
        result = self._recognize_with_patterns(text_lower)

        # Check for custom commands
        if result.intent == Intent.UNRECOGNIZED:
            custom_result = self._check_custom_commands(text_lower)
            if custom_result.intent != Intent.UNRECOGNIZED:
                return custom_result

        return result

    def _recognize_with_patterns(self, text: str) -> IntentResult:
        """
        Recognize intent using regex pattern matching.

        Args:
            text (str): Lowercased text

        Returns:
            IntentResult: Recognized intent
        """
        best_intent = Intent.UNRECOGNIZED
        best_confidence = 0.0

        for intent, patterns in self.intent_patterns.items():
            for pattern, confidence in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    if confidence > best_confidence:
                        best_confidence = confidence
                        best_intent = intent

        return IntentResult(
            intent=best_intent,
            confidence=best_confidence,
            entities={},
            raw_text=text
        )

    def _recognize_with_nltk(self, text: str) -> IntentResult:
        """
        Recognize intent using NLTK tokenization and analysis.

        Args:
            text (str): Lowercased text

        Returns:
            IntentResult: Recognized intent with entities
        """
        try:
            # Tokenize and remove stop words
            tokens = word_tokenize(text)
            tokens = [t for t in tokens if t.isalnum() and t not in self.stop_words]

            # Extract potential entities
            entities = {}

            # Check for time patterns
            time_match = re.search(r'(\d{1,2}(:\d{2})?\s*(am|pm)?)', text)
            if time_match:
                entities['time'] = time_match.group(1)

            # Check for date patterns
            date_match = re.search(r'(tomorrow|today|yesterday|next week|in \d+ (days?|weeks?|months?))', text)
            if date_match:
                entities['date'] = date_match.group(1)

            # Check for email patterns
            email_match = re.search(r'([\w\.-]+@[\w\.-]+\.\w+)', text)
            if email_match:
                entities['email'] = email_match.group(1)

            # Check for numeric values (reminders, etc.)
            number_match = re.search(r'(\d+)\s*(seconds?|minutes?|hours?|days?)', text)
            if number_match:
                entities['value'] = number_match.group(1)
                entities['unit'] = number_match.group(2)

            # Calculate confidence based on tokens
            base_confidence = 0.7
            token_count = len(tokens)
            confidence = min(base_confidence + (token_count * 0.05), 0.95)

            # Re-run pattern matching for verification
            result = self._recognize_with_patterns(text)
            result.confidence = max(result.confidence, confidence)

            if entities:
                result.entities = entities

            return result

        except Exception as e:
            logger.warning(f"NLTK recognition failed: {e}")
            return self._recognize_with_patterns(text)

    def _check_custom_commands(self, text: str) -> IntentResult:
        """Check if text matches any custom commands."""
        if not self.custom_commands:
            return IntentResult(
                intent=Intent.UNRECOGNIZED,
                confidence=0.0,
                entities={},
                raw_text=text
            )

        for command, action in self.custom_commands.items():
            if command in text:
                return IntentResult(
                    intent=Intent.CUSTOM_COMMAND,
                    confidence=0.9,
                    entities={'action': action},
                    raw_text=text
                )

        return IntentResult(
            intent=Intent.UNRECOGNIZED,
            confidence=0.0,
            entities={},
            raw_text=text
        )

    def load_custom_commands(self, commands: Dict[str, str]) -> None:
        """
        Load custom commands from external configuration.

        Args:
            commands (Dict[str, str]): Command-action mapping
        """
        self.custom_commands = commands
        logger.info(f"Loaded {len(commands)} custom commands")

    def clear_custom_commands(self) -> None:
        """Clear all custom commands."""
        self.custom_commands = {}
        logger.info("Cleared custom commands")


def create_intent_recognizer() -> IntentRecognizer:
    """
    Factory function to create an intent recognizer instance.

    Returns:
        IntentRecognizer: Configured intent recognition instance
    """
    return IntentRecognizer()
