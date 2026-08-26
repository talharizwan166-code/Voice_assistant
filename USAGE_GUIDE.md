# Voice Assistant - Usage Guide

## Quick Start

### Option 1: Run Assistant (Auto Text Mode)
```bash
python assistant.py
```
**What happens:**
- If microphone is available → Voice mode
- If microphone NOT available → Automatically switches to text mode
- Type your commands instead of speaking

### Option 2: Run Demo (Interactive Menu)
```bash
python demo.py
```
**Features:**
- Menu-driven interface
- Show features and sample commands
- Check dependencies
- Text mode option

## Commands You Can Use

### Basic Commands
- `hello` / `hi` → Greet the assistant
- `goodbye` / `exit` → Exit the program
- `help` → Show available commands
- `what time is it` → Get current time
- `what's the date` → Get current date

### Advanced Commands
- `search [topic]` → Open Google search
- `what's the weather` → Get weather (requires API key)
- `send an email` → Send email (requires Gmail setup)
- `remind me in [time]` → Set reminder
- `who invented Python` → Ask knowledge questions
- `open github` → Custom commands (15 available)

## Setup Requirements

### Already Installed ✅
- Python 3.14
- All dependencies (SpeechRecognition, pyttsx3, nltk, requests, wikipedia)
- Custom commands (15 loaded)

### Optional Setup
1. **API Keys** (for weather feature):
   - Already configured in `.env`
   - OpenWeatherMap API: Configured for Peshawar
   - Gmail: Already configured

2. **PyAudio** (for voice input):
   - Currently NOT installed
   - **Not required** - text mode works perfectly without it
   - To install (optional): `pip install pyaudio`

## Current Status

✅ **Working Features:**
- Text input/output
- Intent recognition (NLTK)
- Time and date queries
- Web search integration
- Custom commands (15 commands)
- Conversation history
- All core functionality

⚠️ **Not Available (Optional):**
- Microphone input (requires PyAudio)
- Text-to-speech still works for responses

## Troubleshooting

### Issue: "Microphone not available"
**Solution:** This is expected and handled automatically!
- The assistant switches to text mode
- Type commands instead of speaking
- All features work the same

### Issue: Unicode/Emoji errors
**Solution:** Already fixed!
- All emoji characters replaced with ASCII
- Works on Windows CP1252 encoding

### Issue: Infinite loop
**Solution:** Already fixed!
- Microphone check added
- Graceful fallback to text mode

## Examples

### Example Session
```
You: hello
Assistant: Hi there! What can I do for you?

You: what time is it
Assistant: The current time is 02:38 PM.

You: help
Assistant: I can help you with: time and date, web searches, weather, 
sending emails, setting reminders, answering questions, and custom 
commands. Say 'goodbye' to exit.

You: goodbye
Assistant: Goodbye! Have a great day!
```

## Project Status

✅ **Production Ready**
- All critical errors fixed
- Text mode working perfectly
- All tests passing
- Ready for deployment

---

**Last Updated:** August 2, 2026  
**Version:** 2.0 (Fixed & Enhanced)  
**Status:** WORKING ✅
