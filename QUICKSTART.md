# Quick Setup Guide

## 🚀 Quick Start (5 Minutes)

### Step 1: Install Python
Download Python 3.8+ from https://python.org

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

**Activate it:**
- Windows: `venv\Scripts\activate`
- macOS/Linux: `source venv/bin/activate`

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Windows PyAudio Issue?**
```bash
pip install pipwin
pipwin install pyaudio
```

### Step 4: Configure Environment
1. Copy `.env.example` to `.env`
2. Add your API keys to `.env`

### Step 5: Get API Keys

**OpenWeatherMap (Free):**
1. Visit https://openweathermap.org/api
2. Sign up → Get API key
3. Add to `.env`: `OPENWEATHER_API_KEY=your_key`

**Gmail App Password:**
1. Visit https://myaccount.google.com/apppasswords
2. Generate app password
3. Add to `.env`: `GMAIL_APP_PASSWORD=your_password`

### Step 6: Run Demo
```bash
python demo.py
```

### Step 7: Run Voice Assistant
```bash
python assistant.py
```

## 📝 Test Your Setup

### Test 1: Check Dependencies
```bash
python demo.py
# Select option 4
```

### Test 2: Text Mode
```bash
python demo.py
# Select option 1
# Type: "what time is it?"
```

### Test 3: Voice Mode
```bash
python assistant.py
# Say: "Hello"
```

## ⚠️ Common Setup Issues

### "No module named X"
```bash
pip install -r requirements.txt
```

### "Microphone not found"
- Check microphone connection
- Run as administrator
- Check system permissions

### "Weather API error"
- Verify API key in `.env`
- Check internet connection

### "Gmail authentication failed"
- Use App Password, not regular password
- Check `.env` credentials

## 🎯 First Commands to Try

1. **"Hello"** - Test greeting
2. **"What time is it?"** - Test time
3. **"Search Python"** - Test web search
4. **"What's the weather?"** - Test API
5. **"Help"** - Show all commands
6. **"Goodbye"** - Exit

## 📚 Next Steps

- Read `README.md` for full documentation
- Customize `config.py` for your preferences
- Add custom commands to `custom_commands.json`
- Enable wake word in `config.py`

## 🆘 Need Help?

1. Check `README.md` Troubleshooting section
2. Review logs in `voice_assistant.log`
3. Enable debug mode in `config.py`
4. Verify all dependencies installed

---

**Happy Voice Assisting! 🎤**
