import random

computer_number = random.randint(1, 100)

while True:

    player_supposition = input("Guess the number (1-100): ")

    if not player_supposition.isdigit():
        print("You have to enter a valid number")
        continue

    player_number = int(player_supposition)

    if player_number == computer_number:
        print("You guessed the number!")
        break
    elif player_number < computer_number:
        print("Your number is lower than the number you should guess!")
    elif player_number > computer_number:
        print("Your number is higher than the number you should guess!")
