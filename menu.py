import logic

def show_menu():
    print("\n--- Stone Paper Scissors ---")
    print("1. Play Game")
    print("2. Show Score")
    print("3. Reset Score")
    print("4. Exit")


def handle_choice(choice):
    if choice == "1":
        logic.play_game()

    elif choice == "2":
        logic.show_score()

    elif choice == "3":
        logic.reset_score()

    elif choice == "4":
        print("Exiting...")
        exit()

    else:
        print("Invalid choice")