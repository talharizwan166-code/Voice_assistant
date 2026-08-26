"""
Text-to-Speech Engine Module

Handles converting text responses to speech and playing them through speakers.
Uses pyttsx3 for cross-platform text-to-speech synthesis.
"""

import pyttsx3
import logging
from config import (
    TTS_RATE,
    TTS_VOLUME,
    TTS_VOICE_ID,
    DEBUG_MODE,
    ENABLE_LOGGING
)

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


class SpeechEngine:
    """Handles text-to-speech synthesis and audio output."""

    def __init__(self):
        """Initialize the text-to-speech engine."""
        self.engine = pyttsx3.init()
        self._configure_engine()

        if DEBUG_MODE:
            logger.info("Speech Engine initialized (DEBUG MODE)")
        else:
            logger.info("Speech Engine initialized")

    def _configure_engine(self):
        """Configure the TTS engine with settings from config."""
        try:
            # Set speech rate (words per minute)
            self.engine.setProperty('rate', TTS_RATE)

            # Set volume (0.0 to 1.0)
            self.engine.setProperty('volume', TTS_VOLUME)

            # Set voice (0 = male, 1 = female, platform dependent)
            voices = self.engine.getProperty('voices')
            if len(voices) > TTS_VOICE_ID:
                self.engine.setProperty('voice', voices[TTS_VOICE_ID].id)

            logger.info(
                f"TTS configured - Rate: {TTS_RATE}, "
                f"Volume: {TTS_VOLUME}, Voice ID: {TTS_VOICE_ID}"
            )
        except Exception as e:
            logger.error(f"Error configuring TTS engine: {e}")

    def speak(self, text: str) -> None:
        """
        Convert text to speech and play it.

        Args:
            text (str): The text to convert to speech
        """
        if not text or not isinstance(text, str):
            logger.warning("Invalid text provided to speak()")
            return

        try:
            if DEBUG_MODE:
                logger.info(f"Speaking: '{text}'")

            self.engine.say(text)
            self.engine.runAndWait()

        except Exception as e:
            logger.error(f"Error during speech synthesis: {e}")

    def speak_async(self, text: str) -> None:
        """
        Queue text for speech synthesis (non-blocking).

        Args:
            text (str): The text to queue for speech
        """
        if not text or not isinstance(text, str):
            logger.warning("Invalid text provided to speak_async()")
            return

        try:
            self.engine.say(text)
            # Don't wait for completion (non-blocking)
            logger.info(f"Queued for speech: '{text}'")

        except Exception as e:
            logger.error(f"Error queueing speech: {e}")

    def stop(self) -> None:
        """Stop any ongoing speech synthesis."""
        try:
            self.engine.stop()
            logger.info("Speech synthesis stopped")
        except Exception as e:
            logger.error(f"Error stopping speech: {e}")

    def set_rate(self, rate: int) -> None:
        """
        Set the speech rate (words per minute).

        Args:
            rate (int): Words per minute (typically 50-200)
        """
        try:
            if 50 <= rate <= 300:
                self.engine.setProperty('rate', rate)
                logger.info(f"Speech rate changed to {rate} WPM")
            else:
                logger.warning(f"Invalid rate {rate}. Using default.")

        except Exception as e:
            logger.error(f"Error setting speech rate: {e}")

    def set_volume(self, volume: float) -> None:
        """
        Set the volume level.

        Args:
            volume (float): Volume level (0.0 to 1.0)
        """
        try:
            if 0.0 <= volume <= 1.0:
                self.engine.setProperty('volume', volume)
                logger.info(f"Volume changed to {volume}")
            else:
                logger.warning(f"Invalid volume {volume}. Using default.")

        except Exception as e:
            logger.error(f"Error setting volume: {e}")

    def set_voice(self, voice_id: int) -> None:
        """
        Set the voice (male or female, platform dependent).

        Args:
            voice_id (int): Voice ID (0=male, 1=female)
        """
        try:
            voices = self.engine.getProperty('voices')
            if voice_id < len(voices):
                self.engine.setProperty('voice', voices[voice_id].id)
                logger.info(f"Voice changed to ID {voice_id}")
            else:
                logger.warning(f"Voice ID {voice_id} not available")

        except Exception as e:
            logger.error(f"Error setting voice: {e}")

    def list_voices(self) -> list:
        """
        List all available voices on the system.

        Returns:
            list: List of available voice objects
        """
        try:
            voices = self.engine.getProperty('voices')
            for i, voice in enumerate(voices):
                logger.info(f"Voice {i}: {voice.name} ({voice.id})")
            return voices

        except Exception as e:
            logger.error(f"Error listing voices: {e}")
            return []

    def speak_sequence(self, text_list: list) -> None:
        """
        Speak a sequence of text strings in order.

        Args:
            text_list (list): List of strings to speak
        """
        try:
            for text in text_list:
                self.speak(text)
                logger.info(f"Spoke sequence item: '{text}'")

        except Exception as e:
            logger.error(f"Error during sequence speaking: {e}")
