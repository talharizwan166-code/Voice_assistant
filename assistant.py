"""
Main Voice Assistant Module

Orchestrates all components: speech recognition, text-to-speech, intent recognition,
weather, email, reminders, and knowledge base.

This is the BEGINNER and ADVANCED version combined.
"""

import os
import sys
import logging
import json
import webbrowser
import re
from datetime import datetime
from typing import Optional, Dict

# Import all modules
from listener import SpeechListener
from speech_engine import SpeechEngine
from intent_recognition import IntentRecognizer, Intent
from weather import WeatherService
from email_sender import EmailSender
from reminder import ReminderSystem
from knowledge import KnowledgeBase

from config import (
    ASSISTANT_NAME,
    WAKE_WORD,
    ENABLE_WAKE_WORD,
    ENABLE_LOGGING,
    LOG_FILE,
    ENABLE_EMAIL,
    ENABLE_WEATHER,
    ENABLE_REMINDERS,
    ENABLE_WEB_SEARCH,
    ENABLE_KNOWLEDGE_BASE,
    ENABLE_CUSTOM_COMMANDS,
    DEBUG_MODE,
    VOICE_FEEDBACK
)

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.DEBUG if DEBUG_MODE else logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE),
            logging.StreamHandler()
        ]
    )
logger = logging.getLogger(__name__)


class VoiceAssistant:
    """Main Voice Assistant orchestrating all functionality."""

    def __init__(self):
        """Initialize all components of the voice assistant."""
        logger.info("=" * 50)
        logger.info("Initializing Voice Assistant...")
        logger.info("=" * 50)

        # Initialize core components
        self.listener = SpeechListener()
        self.speaker = SpeechEngine()
        self.intent_recognizer = IntentRecognizer()

        # Initialize services
        self.weather_service = WeatherService() if ENABLE_WEATHER else None
        self.email_sender = EmailSender() if ENABLE_EMAIL else None
        self.knowledge_base = KnowledgeBase() if ENABLE_KNOWLEDGE_BASE else None

        # Initialize reminder system with callback
        if ENABLE_REMINDERS:
            self.reminder_system = ReminderSystem(callback=self._reminder_callback)
        else:
            self.reminder_system = None

        # Load custom commands
        self.custom_commands = {}
        if ENABLE_CUSTOM_COMMANDS:
            self._load_custom_commands()

        # Conversation history
        self.history = []

        logger.info(f"{ASSISTANT_NAME} initialized successfully!")

    def _load_custom_commands(self) -> None:
        """Load custom commands from JSON file."""
        try:
            commands_file = os.path.join(
                os.path.dirname(__file__),
                'custom_commands.json'
            )

            if os.path.exists(commands_file):
                with open(commands_file, 'r') as f:
                    self.custom_commands = json.load(f)

                self.intent_recognizer.load_custom_commands(self.custom_commands)
                logger.info(f"Loaded {len(self.custom_commands)} custom commands")
            else:
                logger.warning("custom_commands.json not found")

        except Exception as e:
            logger.error(f"Error loading custom commands: {e}")

    def _reminder_callback(self, message: str) -> None:
        """
        Callback function triggered when a reminder fires.

        Args:
            message (str): The reminder message
        """
        logger.info(f"REMINDER TRIGGERED: {message}")
        self.speaker.speak(f"Reminder: {message}")

    def greet(self) -> None:
        """Greet the user."""
        greeting = f"Hello! I'm {ASSISTANT_NAME}, your voice assistant. How can I help you today?"
        self.speaker.speak(greeting)
        logger.info("Greeted user")

    def handle_greeting(self) -> str:
        """Handle greeting intents."""
        responses = [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Greetings! I'm ready to assist you."
        ]
        import random
        return random.choice(responses)

    def handle_goodbye(self) -> str:
        """Handle goodbye intents."""
        return "Goodbye! Have a great day!"

    def handle_time(self) -> str:
        """Handle time query."""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"The current time is {time_str}."

    def handle_date(self) -> str:
        """Handle date query."""
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today's date is {date_str}."

    def handle_search(self, text: str) -> str:
        """
        Handle web search intent.

        Args:
            text (str): User's search query

        Returns:
            str: Response message
        """
        if not ENABLE_WEB_SEARCH:
            return "Web search is currently disabled."

        # Extract search query
        query = text.replace("search", "").replace("google", "").replace("find", "").strip()

        if not query:
            return "What would you like me to search for?"

        try:
            # Open Google search in browser
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            logger.info(f"Opened Google search for: {query}")
            return f"I've opened a Google search for {query}."

        except Exception as e:
            logger.error(f"Error opening browser: {e}")
            return "Sorry, I couldn't open the search in your browser."

    def handle_weather(self, text: str) -> str:
        """
        Handle weather query.

        Args:
            text (str): User's weather query

        Returns:
            str: Weather information
        """
        if not ENABLE_WEATHER or not self.weather_service:
            return "Weather service is currently unavailable."

        # Check if asking about rain
        if "rain" in text.lower() or "umbrella" in text.lower():
            will_rain = self.weather_service.will_rain_today()
            if will_rain:
                return "Yes, rain is expected. You might want to bring an umbrella."
            else:
                return "No rain is expected right now."

        # Get general weather
        response = self.weather_service.get_weather_response()
        return response

    def handle_email(self, text: str) -> str:
        """Handle email sending intent."""
        if not ENABLE_EMAIL or not self.email_sender:
            return "Email feature is currently disabled."

        logger.info("Email sending initiated")
        self.speaker.speak("I'll help you send an email. Who is the recipient?")

        recipient = self.listener.listen()
        if not recipient:
            return "I couldn't hear the recipient email. Please try again."

        self.speaker.speak("What is the subject of the email?")
        subject = self.listener.listen()
        if not subject:
            return "I couldn't hear the subject. Please try again."

        self.speaker.speak("What would you like to say in the email?")
        message = self.listener.listen()
        if not message:
            return "I couldn't hear the message. Please try again."

        success = self.email_sender.send_email(recipient, subject, message)
        if success:
            return f"Email sent successfully to {recipient}."
        else:
            return "Sorry, I couldn't send the email. Please check your credentials."

    def handle_reminder(self, text: str) -> str:
        """Handle reminder setting intent."""
        if not ENABLE_REMINDERS or not self.reminder_system:
            return "Reminders are currently disabled."

        time_match = re.search(r'(\d+)\s*(seconds?|minutes?|hours?|days?)', text.lower())

        if not time_match:
            self.speaker.speak("When would you like to be reminded? Please say a number and unit.")
            text = self.listener.listen()
            time_match = re.search(r'(\d+)\s*(seconds?|minutes?|hours?|days?)', text.lower())

        if not time_match:
            return "I couldn't understand the reminder time. Please try again."

        value = int(time_match.group(1))
        unit = time_match.group(2).lower()

        multipliers = {
            'second': 1, 'seconds': 1,
            'minute': 60, 'minutes': 60,
            'hour': 3600, 'hours': 3600,
            'day': 86400, 'days': 86400
        }

        seconds = value * multipliers.get(unit, 60)

        self.speaker.speak("What should the reminder be about?")
        reminder_text = self.listener.listen()

        if not reminder_text:
            reminder_text = "Time for your reminder!"

        reminder_id = self.reminder_system.set_reminder(reminder_text, seconds)

        if reminder_id:
            return f"Reminder set for {value} {unit}."
        else:
            return "I couldn't set the reminder. Maximum reminders reached."

    def handle_knowledge(self, text: str) -> str:
        """Handle knowledge/Q&A intent."""
        if not ENABLE_KNOWLEDGE_BASE or not self.knowledge_base:
            return "Knowledge base is currently unavailable."

        answer = self.knowledge_base.answer_question(text)

        if answer:
            logger.info(f"Answered knowledge question: {text}")
            return answer
        else:
            return "I couldn't find information about that topic."

    def handle_custom_command(self, action: str) -> str:
        """Handle custom command intent."""
        try:
            webbrowser.open(action)
            logger.info(f"Opened custom command: {action}")
            return f"I've opened {action} for you."
        except Exception as e:
            logger.error(f"Error opening custom command: {e}")
            return "Sorry, I couldn't open that for you."

    def show_help(self) -> str:
        """Show available commands."""
        return (
            "I can help you with: time and date, web searches, weather, "
            "sending emails, setting reminders, answering questions, "
            "and custom commands. Say 'goodbye' to exit."
        )

    def process_command(self, text: str) -> str:
        """Process a voice command and return response."""
        if not text:
            return "Sorry, I didn't catch that. Please repeat."

        self.history.append({
            'timestamp': datetime.now().isoformat(),
            'user': text,
            'type': 'user'
        })

        logger.info(f"Processing command: {text}")

        result = self.intent_recognizer.recognize(text)
        logger.info(f"Intent: {result.intent.value} (confidence: {result.confidence})")

        response = ""

        try:
            if result.intent == Intent.GREETING:
                response = self.handle_greeting()
            elif result.intent == Intent.GOODBYE:
                response = self.handle_goodbye()
            elif result.intent == Intent.TIME:
                response = self.handle_time()
            elif result.intent == Intent.DATE:
                response = self.handle_date()
            elif result.intent == Intent.SEARCH:
                response = self.handle_search(text)
            elif result.intent == Intent.WEATHER:
                response = self.handle_weather(text)
            elif result.intent == Intent.EMAIL:
                response = self.handle_email(text)
            elif result.intent == Intent.REMINDER:
                response = self.handle_reminder(text)
            elif result.intent == Intent.KNOWLEDGE:
                response = self.handle_knowledge(text)
            elif result.intent == Intent.CUSTOM_COMMAND:
                response = self.handle_custom_command(result.entities.get('action', ''))
            elif result.intent == Intent.HELP:
                response = self.show_help()
            else:
                response = "I'm not sure how to help with that. Say 'help' for available commands."
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            response = "Sorry, an error occurred. Please try again."

        self.history.append({
            'timestamp': datetime.now().isoformat(),
            'assistant': response,
            'intent': result.intent.value,
            'confidence': result.confidence,
            'type': 'assistant'
        })

        return response

    def run_interactive(self) -> None:
        """Run the assistant in interactive mode."""
        logger.info("Starting interactive mode...")

        # Check if microphone is available
        if not self.listener.mic_available:
            logger.warning("Microphone not available - using text mode")
            self._run_text_mode()
            return

        self.greet()

        try:
            while True:
                if ENABLE_WAKE_WORD:
                    logger.info(f"Listening for wake word: '{WAKE_WORD}'")
                    command = self.listener.listen_with_wake_word(WAKE_WORD)
                else:
                    logger.info("Listening for command...")
                    command = self.listener.listen()

                if not command:
                    continue

                response = self.process_command(command)

                if VOICE_FEEDBACK:
                    self.speaker.speak(response)
                else:
                    print(f"{ASSISTANT_NAME}: {response}")

                logger.info(f"Response: {response}")

                if "goodbye" in command.lower() or "exit" in command.lower():
                    logger.info("Exiting...")
                    break

        except KeyboardInterrupt:
            logger.info("Interrupted by user")
            self.speaker.speak("Goodbye!")
        except Exception as e:
            logger.error(f"Error in interactive mode: {e}")

    def _run_text_mode(self) -> None:
        """Run assistant in text mode (no microphone)."""
        print("\n" + "=" * 60)
        print(f"[TEXT MODE] {ASSISTANT_NAME} - Text Input Mode")
        print("Type 'exit' or 'goodbye' to quit")
        print("=" * 60 + "\n")

        self.greet()

        try:
            while True:
                try:
                    user_input = input("You: ").strip()

                    if not user_input:
                        continue

                    response = self.process_command(user_input)
                    print(f"\n{ASSISTANT_NAME}: {response}\n")

                    if user_input.lower() in ['exit', 'goodbye', 'quit', 'bye']:
                        logger.info("Exiting text mode...")
                        break

                except KeyboardInterrupt:
                    print("\n\nInterrupted by user. Goodbye!")
                    break

        except Exception as e:
            logger.error(f"Error in text mode: {e}")

    def get_command_history(self) -> list:
        """Get conversation history."""
        return self.history

    def save_history(self, filename: str = "assistant_history.json") -> None:
        """Save conversation history to file."""
        try:
            with open(filename, 'w') as f:
                json.dump(self.history, f, indent=2)
            logger.info(f"History saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving history: {e}")


def main():
    """Main entry point for the Voice Assistant."""
    try:
        assistant = VoiceAssistant()
        assistant.run_interactive()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
