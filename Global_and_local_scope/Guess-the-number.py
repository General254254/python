import random
list1 = []
for i in range(1,51):
    list1.append(i)
print("let me think of a number between 1 and 50")

computers_choice = random.choice(list1)
users_choice_level = input("Choose level of difficulty... Type 'easy' or 'hard': ").lower()

attempts = 0
if users_choice_level == "easy":
    attempts = 10
elif users_choice_level == "hard":
    attempts = 5

#print(f"computer's choice is {computers_choice}")

while True:
    if attempts == 0:
        print("You lose!")
        break
    else:
        print(f"You have {attempts} attempts remaining to guess the number: ")
        users_choice = int(input("Make a guess: "))
        attempts -= 1
        if users_choice == computers_choice:
            print("That is the correct number!")
            break
        elif users_choice > computers_choice:
            if attempts > 0:
                print("Your guess is too high!")
                print("Try again!")
        elif users_choice < computers_choice:
            if attempts > 0:
                print("Your guess is too low!")
                print("Try again!")


