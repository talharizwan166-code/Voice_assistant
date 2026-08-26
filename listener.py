"""
Speech Recognition Module

Handles capturing voice input from the microphone and converting it to text.
Uses the speech_recognition library to interact with Google Speech Recognition API.
"""

import speech_recognition as sr
import logging
from config import (
    SPEECH_RECOGNITION_TIMEOUT,
    SPEECH_PHRASE_TIME_LIMIT,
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


class SpeechListener:
    """Handles voice input capture and speech-to-text conversion."""

    def __init__(self):
        """Initialize the speech recognition recognizer."""
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.mic_available = True

        try:
            self.microphone = sr.Microphone()
        except Exception as e:
            logger.warning(f"Microphone not available: {e}")
            self.mic_available = False

        # Adjust recognizer settings for better accuracy
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True

        if DEBUG_MODE:
            logger.info("Speech Listener initialized (DEBUG MODE)")
        else:
            logger.info("Speech Listener initialized")

    def listen(self) -> str:
        """
        Listen to microphone input and convert speech to text.

        Returns:
            str: Recognized text from speech, or empty string if recognition failed
        """
        if not self.mic_available or self.microphone is None:
            logger.error("Microphone is not available. Use demo.py for text mode.")
            return ""

        try:
            with self.microphone as source:
                # Adjust microphone for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)

                if DEBUG_MODE:
                    logger.info("Listening for speech...")

                # Listen to audio from microphone
                audio = self.recognizer.listen(
                    source,
                    timeout=SPEECH_RECOGNITION_TIMEOUT,
                    phrase_time_limit=SPEECH_PHRASE_TIME_LIMIT
                )

            # Recognize speech using Google Speech Recognition
            text = self.recognizer.recognize_google(audio)
            text = text.lower().strip()

            logger.info(f"Recognized: '{text}'")
            return text

        except sr.UnknownValueError:
            # Speech was unintelligible
            logger.warning("Speech could not be understood")
            return ""

        except sr.RequestError as e:
            # Network or API error
            logger.error(f"Speech recognition service error: {e}")
            return ""

        except sr.WaitTimeoutError:
            # No speech detected within timeout
            logger.warning("No speech detected within timeout")
            return ""

        except Exception as e:
            # Unexpected error
            logger.error(f"Unexpected error during speech recognition: {e}")
            return ""

    def listen_with_wake_word(self, wake_word: str) -> str:
        """
        Listen continuously until wake word is detected, then capture command.

        Args:
            wake_word (str): The phrase to listen for

        Returns:
            str: Recognized command after wake word
        """
        if not self.mic_available or self.microphone is None:
            logger.error("Microphone is not available. Use demo.py for text mode.")
            return ""

        while True:
            try:
                text = self.listen()

                if wake_word.lower() in text.lower():
                    # Wake word detected, now listen for the actual command
                    logger.info("Wake word detected! Listening for command...")
                    command = self.listen()
                    return command

            except KeyboardInterrupt:
                logger.info("Wake word listening interrupted")
                return ""
            except Exception as e:
                logger.error(f"Error in wake word detection: {e}")
                continue

    def test_microphone(self) -> bool:
        """
        Test microphone connectivity and audio capture.

        Returns:
            bool: True if microphone works, False otherwise
        """
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                logger.info("Testing microphone... please make a sound")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=2)
                logger.info("Microphone test successful")
                return True
        except Exception as e:
            logger.error(f"Microphone test failed: {e}")
            return False
