# Installation & Setup Guide

## Current Status
✅ All 18 project files created successfully  
✅ Project structure verified  
✅ Ready for dependency installation  

## Quick Installation

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

**If pip install takes too long, install individually:**
```bash
pip install SpeechRecognition==3.10.0
pip install pyttsx3==2.90
pip install nltk==3.8.1
pip install requests==2.31.0
pip install wikipedia==1.4.0
pip install python-dotenv==1.0.0
```

### Step 2: Setup Environment Variables
```bash
# Copy template to actual .env file
cp .env.example .env
# or on Windows:
copy .env.example .env
```

### Step 3: Edit .env with Your API Keys

Open `.env` and add:

```env
OPENWEATHER_API_KEY=your_key_from_openweathermap.org
OPENWEATHER_CITY=New York
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_password
```

### Step 4: Verify Installation
```bash
python verify.py
```

All checks should show `[OK]`.

### Step 5: Run Demo
```bash
python demo.py
```

Choose option 1 for text mode or option 2 to see features.

### Step 6: Run Voice Assistant
```bash
python assistant.py
```

Start speaking commands!

## Getting API Keys

### OpenWeatherMap (Free)
1. Visit https://openweathermap.org/api
2. Sign up for free account
3. Go to API keys section
4. Copy the key
5. Paste into .env

### Gmail App Password
1. Go to https://myaccount.google.com/apppasswords
2. Select Mail and your device
3. Click Generate
4. Copy the 16-character password
5. Paste into .env

## Troubleshooting Installation

### "No module named X"
```bash
pip install -r requirements.txt
```

### PyAudio issues (Windows)
```bash
pip install pipwin
pipwin install pyaudio
```

### MacOS issues
```bash
brew install portaudio
pip install pyaudio
```

### Linux issues
```bash
sudo apt-get install python3-pyaudio
# or
sudo apt-get install libasound-dev
pip install pyaudio
```

## Files Created (18 Total)

### Core Modules (9)
- config.py - Configuration
- assistant.py - Main orchestrator
- listener.py - Speech recognition
- speech_engine.py - Text-to-speech
- intent_recognition.py - NLP
- weather.py - Weather API
- email_sender.py - Gmail integration
- reminder.py - Background reminders
- knowledge.py - Wikipedia Q&A

### Utilities (2)
- demo.py - Interactive demo
- verify.py - Project verification

### Configuration (4)
- custom_commands.json - Voice commands
- requirements.txt - Dependencies
- .env.example - Environment template
- .gitignore - Git security

### Documentation (3)
- README.md - Full documentation
- QUICKSTART.md - Quick start
- ARCHITECTURE.md - Design guide
- PROJECT_SUMMARY.md - Overview

## Next Steps

1. ✅ Install dependencies
2. ✅ Setup .env with API keys
3. ✅ Run verify.py
4. ✅ Run demo.py
5. ✅ Run assistant.py

## Support

- Check README.md for full documentation
- Run verify.py to check setup
- Enable DEBUG_MODE in config.py for verbose logging
- Check voice_assistant.log for errors

**Ready to go! Install dependencies and start using your Voice Assistant! 🎤**
