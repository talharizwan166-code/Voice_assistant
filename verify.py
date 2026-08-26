"""
Project Verification Script

Checks if all Voice Assistant files are present and properly configured.
Verifies dependencies and basic functionality.
"""

import os
import sys
import json

def check_file_exists(filepath, description):
    """Check if a file exists."""
    exists = os.path.isfile(filepath)
    status = "[OK]" if exists else "[FAIL]"
    print(f"{status} {description:<40} {filepath}")
    return exists

def check_directory_structure():
    """Verify all required files exist."""
    print("\n" + "=" * 70)
    print("[*] CHECKING PROJECT STRUCTURE")
    print("=" * 70 + "\n")

    base_path = os.path.dirname(__file__)
    all_exist = True

    print("Core Modules:")
    files = [
        ("config.py", "Configuration"),
        ("assistant.py", "Main Assistant"),
        ("listener.py", "Speech Recognition"),
        ("speech_engine.py", "Text-to-Speech"),
        ("intent_recognition.py", "Intent Recognition"),
        ("weather.py", "Weather Service"),
        ("email_sender.py", "Email Service"),
        ("reminder.py", "Reminder System"),
        ("knowledge.py", "Knowledge Base"),
    ]

    for filename, desc in files:
        filepath = os.path.join(base_path, filename)
        if not check_file_exists(filepath, desc):
            all_exist = False

    print("\nConfiguration Files:")
    config_files = [
        ("custom_commands.json", "Custom Commands"),
        ("requirements.txt", "Dependencies"),
        (".env.example", "Environment Template"),
        (".gitignore", "Git Ignore"),
    ]

    for filename, desc in config_files:
        filepath = os.path.join(base_path, filename)
        if not check_file_exists(filepath, desc):
            all_exist = False

    print("\nDocumentation:")
    docs = [
        ("README.md", "Main Documentation"),
        ("QUICKSTART.md", "Quick Start Guide"),
        ("ARCHITECTURE.md", "Architecture Guide"),
    ]

    for filename, desc in docs:
        filepath = os.path.join(base_path, filename)
        if not check_file_exists(filepath, desc):
            all_exist = False

    print("\nDemo & Testing:")
    test_files = [
        ("demo.py", "Demo Script"),
    ]

    for filename, desc in test_files:
        filepath = os.path.join(base_path, filename)
        if not check_file_exists(filepath, desc):
            all_exist = False

    return all_exist

def check_imports():
    """Verify core modules can be imported."""
    print("\n" + "=" * 70)
    print("[*] CHECKING IMPORTS")
    print("=" * 70 + "\n")

    modules_to_check = [
        ("config", "Configuration Module"),
        ("intent_recognition", "Intent Recognition"),
        ("speech_engine", "Speech Engine"),
        ("listener", "Listener Module"),
        ("weather", "Weather Module"),
        ("email_sender", "Email Sender"),
        ("reminder", "Reminder System"),
        ("knowledge", "Knowledge Base"),
    ]

    all_imported = True

    for module_name, description in modules_to_check:
        try:
            __import__(module_name)
            print(f"[OK] {description:<40} ({module_name})")
        except ImportError as e:
            print(f"[FAIL] {description:<40} - {str(e)[:30]}")
            all_imported = False
        except Exception as e:
            print(f"[WARN] {description:<40} - {str(e)[:30]}")

    return all_imported

def check_dependencies():
    """Check if external dependencies are installed."""
    print("\n" + "=" * 70)
    print("[*] CHECKING EXTERNAL DEPENDENCIES")
    print("=" * 70 + "\n")

    required = {
        'speech_recognition': 'Speech Recognition',
        'pyttsx3': 'Text-to-Speech',
        'nltk': 'NLP (NLTK)',
        'requests': 'HTTP Requests',
        'wikipedia': 'Wikipedia Integration',
    }

    all_installed = True

    for package, description in required.items():
        try:
            __import__(package)
            print(f"[OK] {description:<40} ({package})")
        except ImportError:
            print(f"[FAIL] {description:<40} ({package}) - NOT INSTALLED")
            all_installed = False

    return all_installed

def check_config_file():
    """Verify config.py is properly set up."""
    print("\n" + "=" * 70)
    print("[*] CHECKING CONFIGURATION")
    print("=" * 70 + "\n")

    try:
        import config

        settings = [
            ('ASSISTANT_NAME', 'Assistant Name'),
            ('ENABLE_LOGGING', 'Logging Enabled'),
            ('SPEECH_RECOGNITION_TIMEOUT', 'Recognition Timeout'),
            ('TTS_RATE', 'Speech Rate'),
        ]

        all_configured = True
        for attr, desc in settings:
            if hasattr(config, attr):
                value = getattr(config, attr)
                print(f"[OK] {desc:<40} = {value}")
            else:
                print(f"[FAIL] {desc:<40} - NOT FOUND")
                all_configured = False

        return all_configured

    except Exception as e:
        print(f"[FAIL] Error reading config: {e}")
        return False

def check_custom_commands():
    """Verify custom_commands.json is valid."""
    print("\n" + "=" * 70)
    print("[*] CHECKING CUSTOM COMMANDS")
    print("=" * 70 + "\n")

    try:
        with open('custom_commands.json', 'r') as f:
            commands = json.load(f)

        print(f"[OK] Custom commands file is valid JSON")
        print(f"   Loaded {len(commands)} commands:")

        for cmd, action in list(commands.items())[:5]:
            print(f"   - '{cmd}' -> {action[:40]}")

        if len(commands) > 5:
            print(f"   ... and {len(commands) - 5} more")

        return True

    except FileNotFoundError:
        print(f"[WARN] custom_commands.json not found")
        return True
    except json.JSONDecodeError:
        print(f"[FAIL] custom_commands.json is not valid JSON")
        return False
    except Exception as e:
        print(f"[WARN] Error reading custom commands: {e}")
        return True

def print_summary(results):
    """Print final summary."""
    print("\n" + "=" * 70)
    print("[*] VERIFICATION SUMMARY")
    print("=" * 70 + "\n")

    checks = {
        'Structure': results.get('structure', False),
        'Core Imports': results.get('imports', False),
        'Dependencies': results.get('dependencies', False),
        'Configuration': results.get('config', False),
        'Custom Commands': results.get('commands', False),
    }

    all_passed = True
    for check, passed in checks.items():
        status = "[OK]" if passed else "[FAIL]"
        print(f"{status} {check}")
        if not passed:
            all_passed = False

    print("\n" + "=" * 70)

    if all_passed:
        print("[OK] ALL CHECKS PASSED - Voice Assistant is ready to use!")
        print("\nNext steps:")
        print("  1. Create .env file from .env.example")
        print("  2. Add your API keys to .env")
        print("  3. Run: python demo.py")
        print("  4. Run: python assistant.py")
    else:
        print("[FAIL] Some checks failed - Please see details above")
        print("\nTo fix:")
        print("  1. Review any [FAIL] items")
        print("  2. Follow QUICKSTART.md for setup")
        print("  3. Ensure all dependencies installed: pip install -r requirements.txt")

    print("\n" + "=" * 70 + "\n")

    return all_passed

def main():
    """Run all verification checks."""
    print("\n")
    print("=" * 70)
    print("\n  VOICE ASSISTANT - PROJECT VERIFICATION")
    print("\n" + "=" * 70)

    results = {
        'structure': check_directory_structure(),
        'imports': check_imports(),
        'dependencies': check_dependencies(),
        'config': check_config_file(),
        'commands': check_custom_commands(),
    }

    all_passed = print_summary(results)

    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()
