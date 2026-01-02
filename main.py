# Rock, paper, scissors
# Determine who won and who lost
# Getting computer to choose between, rock, paper or scissors

import random
choices = ["Rock", "Paper", "Scissors"]

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for paper or 2 for Scissors. \n"))
computer_choice = random.randint(0, 2)

if user_choice == computer_choice:
    print(f"You chose: {choices[user_choice]} \nComputer Chose: {choices[computer_choice]} \nIt's a draw.")
elif user_choice >= 3 or user_choice < 0:
    print("Invalid Number. You Lose.")
elif user_choice == 2 and computer_choice == 0:
    print(f"You chose: {choices[user_choice]} \nComputer Chose: {choices[computer_choice]} \nYou Lose.")
elif user_choice == 0 and computer_choice == 2:
    print(f"You chose: {choices[user_choice]} \nComputer Chose: {choices[computer_choice]} \nYou Win.")
elif user_choice < computer_choice:
    print(f"You chose: {choices[user_choice]} \nComputer Chose: {choices[computer_choice]} \nYou Lose.")
elif user_choice > computer_choice:
    print(f"You chose: {choices[user_choice]} \nComputer Chose: {choices[computer_choice]} \nYou Win.")



