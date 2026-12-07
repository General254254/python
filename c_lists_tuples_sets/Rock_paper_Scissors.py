import random
list = ["Rock", "Paper", "Scissors"]

computers_choice = random.randint(0,2)
users_choice = int(input("Enter a number btw 0 - 2  \n 0 for Rock \n 1 for paper \n 2 for Scissors: "))
if users_choice >= 3 or users_choice < 0:
    print('invalid input you lose')

else:
    print(f"computer chose {list[computers_choice]}")

    if computers_choice == users_choice:
        print("draw")
    elif computers_choice == 2 and users_choice == 0:
        print("You win")
    elif computers_choice == 0 and users_choice == 2:
        print("you lose")    

    elif computers_choice > users_choice:
        print("You lose")

    elif users_choice > computers_choice:
        print("You win")




