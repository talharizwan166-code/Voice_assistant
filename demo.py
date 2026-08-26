"""
Demo Script for Voice Assistant

This script demonstrates the capabilities of the voice assistant
without requiring full microphone interaction.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from assistant import VoiceAssistant
from config import ASSISTANT_NAME

def print_separator():
    """Print visual separator."""
    print("\n" + "=" * 60 + "\n")

def demo_text_mode():
    """Run assistant in text mode for demonstration."""
    print_separator()
    print(f"[VOICE] {ASSISTANT_NAME} - Text Mode Demo")
    print("Type 'exit' or 'goodbye' to quit")
    print_separator()

    try:
        assistant = VoiceAssistant()
        print(f"\n[OK] {ASSISTANT_NAME} initialized successfully!")
        print("\nYou can type commands instead of speaking them.\n")

        while True:
            try:
                # Get text input instead of voice
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                # Process command
                response = assistant.process_command(user_input)
                print(f"\n{ASSISTANT_NAME}: {response}\n")

                # Check for exit
                if user_input.lower() in ['exit', 'goodbye', 'quit', 'bye']:
                    break

            except KeyboardInterrupt:
                print("\n\nInterrupted by user. Goodbye!")
                break

    except Exception as e:
        print(f"\n[ERROR] {e}")
        sys.exit(1)

def demo_features():
    """Show available features."""
    print_separator()
    print("*** VOICE ASSISTANT FEATURES ***")
    print_separator()

    features = {
        "Beginner Features": [
            "[OK] Voice recognition and speech output",
            "[OK] Time and date queries",
            "[OK] Web search integration",
            "[OK] Greeting system",
            "[OK] Error handling"
        ],
        "Advanced Features": [
            "[OK] Natural Language Processing",
            "[OK] Weather forecasts (OpenWeatherMap)",
            "[OK] Email sending (Gmail SMTP)",
            "[OK] Reminder system with threading",
            "[OK] Wikipedia knowledge base",
            "[OK] Custom voice commands",
            "[OK] Conversation history"
        ]
    }

    for category, items in features.items():
        print(f"\n*** {category}:")
        for item in items:
            print(f"   {item}")

    print_separator()

def demo_sample_commands():
    """Show sample commands."""
    print_separator()
    print("*** SAMPLE COMMANDS ***")
    print_separator()

    commands = {
        "Time & Date": [
            "What time is it?",
            "What's today's date?"
        ],
        "Search": [
            "Search Python tutorials",
            "Google machine learning"
        ],
        "Weather": [
            "What's the weather?",
            "Will I need an umbrella?"
        ],
        "Email": [
            "Send an email",
            "I want to email someone"
        ],
        "Reminders": [
            "Remind me in 30 seconds",
            "Set a reminder in 5 minutes"
        ],
        "Knowledge": [
            "Who invented Python?",
            "What is artificial intelligence?"
        ],
        "Custom": [
            "Open GitHub",
            "Open YouTube"
        ]
    }

    for category, cmds in commands.items():
        print(f"\n*** {category}:")
        for cmd in cmds:
            print(f"   - {cmd}")

    print_separator()

def check_dependencies():
    """Check if all dependencies are installed."""
    print_separator()
    print("[*] CHECKING DEPENDENCIES")
    print_separator()

    required = [
        'speech_recognition',
        'pyttsx3',
        'nltk',
        'requests',
        'wikipedia'
    ]

    all_installed = True

    for package in required:
        try:
            __import__(package)
            print(f"[OK] {package:<20} - Installed")
        except ImportError:
            print(f"[FAIL] {package:<20} - NOT FOUND")
            all_installed = False

    print_separator()

    if all_installed:
        print("[OK] All dependencies installed!")
    else:
        print("[FAIL] Missing dependencies. Run: pip install -r requirements.txt")

    return all_installed

def main():
    """Main demo entry point."""
    print("\n" + "[VOICE]" * 30)
    print(f"\n  PYTHON VOICE ASSISTANT - DEMO MODE")
    print("\n" + "[VOICE]" * 30)

    while True:
        print("\n*** DEMO OPTIONS:")
        print("  1. Run Text Mode (type commands)")
        print("  2. Show Features")
        print("  3. Show Sample Commands")
        print("  4. Check Dependencies")
        print("  5. Exit")

        choice = input("\nSelect option (1-5): ").strip()

        if choice == '1':
            demo_text_mode()
        elif choice == '2':
            demo_features()
        elif choice == '3':
            demo_sample_commands()
        elif choice == '4':
            check_dependencies()
        elif choice == '5':
            print("\nGoodbye! [WAVE]\n")
            break
        else:
            print("\n[FAIL] Invalid option. Please select 1-5.")

if __name__ == "__main__":
    main()
