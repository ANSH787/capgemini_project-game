import random

# Colors (ANSI escape codes)
RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
CYAN = "\033[36m"
YELLOW = "\033[33m"

def get_computer_choice():
    return random.choice(["stone", "paper", "scissors"])


def print_header(title):
    print(CYAN + "\n" + "="*40)
    print(title.center(40))
    print("="*40 + RESET)


def print_result(text, color):
    print(color + text + RESET)