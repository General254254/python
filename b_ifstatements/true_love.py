man = input("Enter the Man's Name: ")
woman =input("Enter the Woman's Name: ")
names = man.lower() + woman.lower()

true = names.count("t") + names.count("r") + names.count("u") + names.count("e")
love = names.count("l") + names.count("o") + names.count("v") + names.count("e")

add = str(true) + str(love)
score = int(add)

if score >= 90:
    print(f"Your score is {score}% \n go to paris")
elif 40 <= score and score <= 50:
    print(f"Your score is {score}% \n you deserve each other")
else:
    print(f"Your score if {score}")