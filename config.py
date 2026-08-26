"""
Configuration file for Voice Assistant.

Store sensitive credentials and API keys here.
Never commit this file to version control!
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==================== OPENWEATHERMAP API ====================
# Get your free API key from: https://openweathermap.org/api
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', 'your_api_key_here')
OPENWEATHER_CITY = os.getenv('OPENWEATHER_CITY', 'New York')
OPENWEATHER_UNITS = 'metric'  # or 'imperial' for Fahrenheit

# ==================== GMAIL CREDENTIALS ====================
# Use Gmail App Passwords, NOT your main password
# Setup: https://myaccount.google.com/apppasswords
GMAIL_ADDRESS = os.getenv('GMAIL_ADDRESS', 'your_email@gmail.com')
GMAIL_APP_PASSWORD = os.getenv('GMAIL_APP_PASSWORD', 'your_app_password_here')
GMAIL_SMTP_SERVER = 'smtp.gmail.com'
GMAIL_SMTP_PORT = 587

# ==================== SPEECH RECOGNITION ====================
# Timeout in seconds for listening to voice input
SPEECH_RECOGNITION_TIMEOUT = 10
# Phrase time limit in seconds
SPEECH_PHRASE_TIME_LIMIT = 5

# ==================== TEXT-TO-SPEECH ====================
# Voice rate (words per minute): 50-200 is typical
TTS_RATE = 150
# Voice volume (0.0 to 1.0)
TTS_VOLUME = 0.9
# Voice selection: 0 = male, 1 = female (platform dependent)
TTS_VOICE_ID = 0

# ==================== ASSISTANT PERSONALITY ====================
ASSISTANT_NAME = 'Assistant'
WAKE_WORD = 'hey assistant'
ENABLE_WAKE_WORD = True
ENABLE_LOGGING = True
LOG_FILE = 'voice_assistant.log'

# ==================== FEATURE FLAGS ====================
ENABLE_EMAIL = True
ENABLE_WEATHER = True
ENABLE_REMINDERS = True
ENABLE_WEB_SEARCH = True
ENABLE_KNOWLEDGE_BASE = True
ENABLE_CUSTOM_COMMANDS = True

# ==================== NLP SETTINGS ====================
NLP_ENGINE = 'nltk'  # 'nltk' or 'transformers'
CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence for intent recognition

# ==================== REMINDER SETTINGS ====================
MAX_REMINDERS = 10  # Maximum concurrent reminders

# ==================== DEVELOPMENT ====================
DEBUG_MODE = False
VOICE_FEEDBACK = True  # Give voice feedback for commands
