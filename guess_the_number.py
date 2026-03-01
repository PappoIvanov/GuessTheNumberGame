import random


while True:
    computer_number = random.randint(1, 100)
    number_of_tries = 5
    you_win_the_game = False

    for _ in range(number_of_tries):

        player_supposition = input("Guess the number (1-100): ")

        if not player_supposition.isdigit():
            print("You have to enter a valid number")
            continue

        player_number = int(player_supposition)

        if player_number > 100 or player_number < 0:
            print("You have to enter a valid number")
            continue

        if player_number == computer_number:
            print("You guessed the number!")
            you_win_the_game = True
            break
        elif player_number < computer_number:
            print("Your number is lower than the number you should guess!")
        elif player_number > computer_number:
            print("Your number is higher than the number you should guess!")

    if not you_win_the_game:
        print("Your attempts finished\nWould you like to play again?\nYes or No?")
        restart = input("Please enter your answer: ").lower().strip()
        while True:

            if restart == "yes":
                break
            elif restart == "no":
                print("Thank you for playing")
                exit()
            else:
                print("Invalid Input!!!\nPlease enter yes or no: ")

            restart = input().lower().strip()

