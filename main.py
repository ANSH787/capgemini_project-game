import os
os.system("")
import menu

while True:
    menu.show_menu()
    choice = input("Enter your choice: ")
    menu.handle_choice(choice)