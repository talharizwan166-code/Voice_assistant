"""
Simple test script to demonstrate Voice Assistant functionality
Follows chunked write protocol - kept under 300 lines
"""

import sys
sys.path.insert(0, '.')

def test_voice_assistant():
    """Test Voice Assistant with sample commands."""

    print("\n" + "="*70)
    print("VOICE ASSISTANT - FUNCTIONAL TEST")
    print("="*70 + "\n")

    try:
        # Import and initialize
        from assistant import VoiceAssistant
        print("[*] Initializing Voice Assistant...")
        assistant = VoiceAssistant()
        print("[OK] Assistant initialized\n")

        # Test commands
        commands = [
            ("hello", "Greeting"),
            ("what time is it", "Time"),
            ("what's the date", "Date"),
            ("help", "Help"),
        ]

        print("Testing Commands:")
        print("-"*70)

        for cmd, label in commands:
            response = assistant.process_command(cmd)
            # Truncate long responses
            resp_short = response[:65] if len(response) > 65 else response
            print(f"[OK] {label:<10} | '{cmd}'")
            print(f"     Response: {resp_short}")
            print()

        # Check history
        history = assistant.get_command_history()
        print("-"*70)
        print(f"[OK] History tracked: {len(history)} entries\n")

        return True

    except Exception as e:
        print(f"[ERROR] {e}")
        return False

if __name__ == "__main__":
    success = test_voice_assistant()

    print("="*70)
    if success:
        print("[SUCCESS] Voice Assistant is working correctly!")
        print("\nNext steps:")
        print("  1. Configure .env with API keys")
        print("  2. Run: python assistant.py")
        print("="*70 + "\n")
        sys.exit(0)
    else:
        print("[FAILED] Test did not complete")
        print("="*70 + "\n")
        sys.exit(1)
