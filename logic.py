from utils import get_computer_choice

# score variables
user_score = 0
computer_score = 0


def determine_winner(user, computer):
    if user == computer:
        return "Draw"

    if (user == "stone" and computer == "scissors") or \
       (user == "paper" and computer == "stone") or \
       (user == "scissors" and computer == "paper"):
        return "You Win"

    return "Computer Wins"


def play_game():
    global user_score, computer_score

    user = input("Enter stone/paper/scissors: ").lower()

    if user not in ["stone", "paper", "scissors"]:
        print("Invalid input")
        return

    computer = get_computer_choice()
    print("Computer chose:", computer)

    result = determine_winner(user, computer)
    print("Result:", result)

    # update score
    if result == "You Win":
        user_score += 1
    elif result == "Computer Wins":
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}")


def show_score():
    print(f"Score -> You: {user_score} | Computer: {computer_score}")


def reset_score():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    print("Score reset")