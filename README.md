# Python Voice Assistant

A complete, production-ready voice assistant built with Python that listens to spoken commands through your microphone and performs useful tasks using speech recognition and text-to-speech synthesis.

## 🎯 Features

### Beginner Features
- ✅ **Voice Input Capture** - Real-time speech recognition via microphone
- ✅ **Text-to-Speech Output** - Natural-sounding voice responses
- ✅ **Greeting System** - Responds to "Hello" and greetings
- ✅ **Time Queries** - Tells current time on demand
- ✅ **Date Queries** - Provides today's date
- ✅ **Google Search** - Opens browser with Google search results
- ✅ **Error Handling** - Gracefully handles unrecognized speech

### Advanced Features
- ✅ **NLP Intent Recognition** - Natural language understanding beyond keyword matching
- ✅ **Email Sending** - Send emails via Gmail using app passwords
- ✅ **Reminder System** - Background reminders with threading
- ✅ **Live Weather** - Real-time weather from OpenWeatherMap API
- ✅ **General Knowledge** - Q&A powered by Wikipedia
- ✅ **Custom Commands** - Easily add and load custom voice commands
- ✅ **Conversation History** - Track and save command history
- ✅ **Comprehensive Logging** - Debug and monitor assistant behavior

## 📋 Project Structure

```
VoiceAssistant/
├── config.py                 # Configuration and credentials
├── listener.py              # Speech recognition module
├── speech_engine.py         # Text-to-speech module
├── intent_recognition.py    # NLP intent recognition
├── weather.py              # Weather API integration
├── email_sender.py         # Email functionality
├── reminder.py             # Reminder system with threading
├── knowledge.py            # Wikipedia knowledge base
├── assistant.py            # Main orchestrator
├── custom_commands.json    # Custom voice commands
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── .env                   # Environment variables (create this)
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Microphone (for voice input)
- Speakers (for voice output)
- Internet connection (for API features)

### Step 1: Clone or Download the Project

```bash
cd VoiceAssistant
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note for Windows users:** If you encounter issues with PyAudio, install it separately:
```bash
pip install pipwin
pipwin install pyaudio
```

### Step 4: Create `.env` File

Create a `.env` file in the project root:

```env
# OpenWeatherMap API
OPENWEATHER_API_KEY=your_api_key_here
OPENWEATHER_CITY=New York

# Gmail Credentials (use App Password, not your regular password)
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_password_here
```

## 🔑 Setup Guides

### OpenWeatherMap API Setup

1. Go to https://openweathermap.org/api
2. Sign up for a free account
3. Navigate to API keys section
4. Copy your API key
5. Add to `.env` file as `OPENWEATHER_API_KEY`

### Gmail App Password Setup

1. Go to https://myaccount.google.com/apppasswords
2. Select "Mail" and "Windows Computer" (or your device)
3. Click "Generate"
4. Copy the 16-character password
5. Add to `.env` file as `GMAIL_APP_PASSWORD`

**Why App Passwords?** For security, Gmail doesn't allow storing your main password. App passwords are more secure and can be revoked anytime.

## ▶️ Running the Assistant

### Basic Usage

```bash
python assistant.py
```

The assistant will:
1. Greet you with a welcome message
2. Start listening for commands
3. Process your voice input
4. Respond with speech and/or actions

### Example Commands

**Time & Date:**
- "What time is it?"
- "What's today's date?"

**Web Search:**
- "Search Python decorators"
- "Google machine learning"

**Weather:**
- "What's the weather like?"
- "Will I need an umbrella?"

**Email:**
- "Send me an email"
- (Follow prompts for recipient, subject, message)

**Reminders:**
- "Remind me in 30 seconds to drink water"
- "Set a reminder in 5 minutes"

**Knowledge:**
- "Who invented Python?"
- "What is machine learning?"

**Custom Commands:**
- "Open GitHub"
- "Open YouTube"
- "Open Gmail"

**Help:**
- "Help" or "What can you do?"

**Exit:**
- "Goodbye" or "Exit"

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Assistant personality
ASSISTANT_NAME = 'Assistant'
WAKE_WORD = 'hey assistant'
ENABLE_WAKE_WORD = True

# Speech settings
TTS_RATE = 150  # Words per minute
TTS_VOLUME = 0.9  # 0.0 to 1.0
TTS_VOICE_ID = 0  # 0=male, 1=female

# Feature flags
ENABLE_EMAIL = True
ENABLE_WEATHER = True
ENABLE_REMINDERS = True
ENABLE_WEB_SEARCH = True
ENABLE_KNOWLEDGE_BASE = True
ENABLE_CUSTOM_COMMANDS = True

# NLP settings
NLP_ENGINE = 'nltk'  # or 'transformers'
CONFIDENCE_THRESHOLD = 0.5
```

## 🔒 Privacy & Security

### What Data is Processed?

1. **Voice Input** - Your speech is sent to Google's Speech Recognition API to convert to text
2. **Text Commands** - Processed locally on your machine for intent recognition
3. **Weather Data** - City name sent to OpenWeatherMap API
4. **Knowledge Queries** - Search terms sent to Wikipedia
5. **Email Content** - Encrypted transmission via Gmail SMTP

### What Data is NOT Stored?

- Your voice recordings are NOT saved
- Speech API doesn't permanently store audio
- Conversation history is stored only locally in `assistant_history.json`
- No telemetry or tracking by this assistant
- Your Gmail credentials are stored only locally in `.env`

### Security Best Practices

1. **Never commit `.env` file** to version control
2. **Use App Passwords** instead of main Gmail password
3. **Keep dependencies updated** with `pip install --upgrade -r requirements.txt`
4. **Review code** before running if downloaded from untrusted sources
5. **Use strong Gmail passwords** with 2FA enabled

## 📝 Supported Commands

### Beginner Commands
| Command | Example | Response |
|---------|---------|----------|
| Greeting | "Hello" | "Hello! How can I help you today?" |
| Time | "What time is it?" | Returns current time |
| Date | "What's today's date?" | Returns today's date |
| Search | "Search Python" | Opens Google search in browser |
| Help | "Help" | Lists available commands |
| Goodbye | "Goodbye" | Exits the assistant |

### Advanced Commands
| Feature | Example |
|---------|---------|
| Weather | "What's the weather?" |
| Rain Check | "Will I need an umbrella?" |
| Email | "Send an email" |
| Reminder | "Remind me in 5 minutes" |
| Knowledge | "Who invented Python?" |
| Custom | "Open GitHub" |

## 🛠️ Troubleshooting

### Issue: "No module named 'speech_recognition'"
**Solution:** Install dependencies: `pip install -r requirements.txt`

### Issue: Microphone not detected
**Solution:** 
- Check microphone connection
- Test with: `python -c "import speech_recognition as sr; sr.Microphone()"`
- Run as administrator (Windows)

### Issue: "Could not understand audio"
**Solution:**
- Speak clearly and at normal volume
- Reduce background noise
- Adjust microphone levels in system settings

### Issue: Gmail authentication fails
**Solution:**
- Verify you're using App Password, not main password
- Check `.env` file has correct credentials
- Enable "Less secure app access" if needed (not recommended)

### Issue: No voice output
**Solution:**
- Check system volume
- Verify speakers/headphones connected
- Test: `python -c "import pyttsx3; engine = pyttsx3.init(); engine.say('Test'); engine.runAndWait()"`

### Issue: Weather API returns 401 error
**Solution:**
- Verify OpenWeatherMap API key in `.env`
- Check API key is active at openweathermap.org
- Free tier allows limited requests

### Issue: Speech recognition is slow
**Solution:**
- Check internet connection
- Reduce ambient noise
- Decrease `SPEECH_RECOGNITION_TIMEOUT` in config.py

## 📚 Understanding the Architecture

### Core Components

1. **listener.py** - Captures audio and converts to text
2. **speech_engine.py** - Converts text to speech output
3. **intent_recognition.py** - Understands user intent from text
4. **assistant.py** - Orchestrates all components
5. **weather.py** - Fetches weather data
6. **email_sender.py** - Sends emails
7. **reminder.py** - Manages background reminders
8. **knowledge.py** - Provides Q&A functionality

### Data Flow

```
User Voice → Microphone → listener.py (Speech-to-Text)
    ↓
intent_recognition.py (NLP Analysis)
    ↓
assistant.py (Command Routing)
    ↓
Appropriate Handler (weather.py, email_sender.py, etc.)
    ↓
Response Generation
    ↓
speech_engine.py (Text-to-Speech) → Speaker Output
```

## 🔄 Adding Custom Commands

Edit `custom_commands.json`:

```json
{
  "open github": "https://github.com",
  "open my project": "https://github.com/your-username/your-project",
  "open work email": "https://mail.google.com"
}
```

Then say: "Open GitHub" and it will open the URL in your browser.

## 📊 Viewing Conversation History

The assistant automatically saves conversation history. View it:

```python
import json

with open('assistant_history.json', 'r') as f:
    history = json.load(f)
    for entry in history:
        print(f"{entry['timestamp']}: {entry.get('user', entry.get('assistant', ''))}")
```

## 🚀 Advanced Usage

### Running in Debug Mode

Edit `config.py`:
```python
DEBUG_MODE = True
```

### Using Different NLP Engine

For more advanced NLP, install transformers:
```bash
pip install transformers torch
```

Then in `config.py`:
```python
NLP_ENGINE = 'transformers'
```

### Changing Voice Settings

```python
from speech_engine import SpeechEngine

engine = SpeechEngine()
engine.set_rate(100)  # Slower speech
engine.set_volume(0.5)  # Quieter
engine.set_voice(1)  # Female voice
```

## 📈 Future Enhancements

- [ ] Multi-language support
- [ ] Calendar integration
- [ ] Smart home control
- [ ] News briefing
- [ ] Spotify/Music control
- [ ] Task management
- [ ] Website automation
- [ ] Sentiment analysis
- [ ] Voice command recording for learning
- [ ] Mobile app integration

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Add new integrations

## 📄 License

This project is provided as-is for educational and personal use.

## 🆘 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review config.py comments
3. Check log files for errors
4. Ensure all dependencies are installed

## 📞 Contact & Updates

For updates and new features, keep this project updated from its source repository.

---

**Version:** 2.0 (Advanced + Beginner)  
**Last Updated:** August 2026  
**Python:** 3.8+  
**Status:** Production Ready ✅
#   V o i c e _ a s s i s t a n t  
 