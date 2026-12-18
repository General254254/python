import logo
import random
import data1
import os
print(logo.header)

score = 0
def display_account_info(account):
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"
def check_answer(guess1, followers1, followers2):
    if followers1 > followers2:
        if guess1 ==1:
            return False
        else:
            return True
    else:
        if guess1 == 1:
            return True
        else:
            return False

account_2 = random.choice(data1.data)

continue_flag = True
while continue_flag:
    account_1 = account_2
    account_2 = random.choice(data1.data)
    while account_1 == account_2:
        account_2 = random.choice(data1.data)


    print(f"Compare 1: {display_account_info(account_1)}")
    print(logo.vs)
    print(f"Compare 2: {display_account_info(account_2)}")

    guess = int(input("who has more followers type 1 or 2: "))
    followers_1 = account_1["follower"]
    followers_2 = account_2["follower"]

    is_correct = check_answer(guess, followers_1, followers_2)
    os.system("clear")
    if is_correct == True:
        score += 1
        print(f"You are right , your score is {score}")
    else:
        print(f"You are wrong , your score is {score}")
        continue_flag = False
