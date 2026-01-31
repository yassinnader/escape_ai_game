# utils.py

import datetime

def format_time():
    """Returns the current time in HH:MM:SS format."""
    return datetime.datetime.now().strftime("%H:%M:%S")

def clear_terminal():
    """Clears the terminal screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Prints a stylized banner (can be used at game start)."""
    print("=" * 40)
    print("     Welcome to Escape AI Game!     ")
    print("=" * 40)

def validate_input(user_input):
    """Strips input and handles any basic sanitization."""
    return user_input.strip().lower()

def log_event(message):
    """Appends a timestamped event message to a log file."""
    with open("game.log", "a") as f:
        f.write(f"[{format_time()}] {message}\n")
