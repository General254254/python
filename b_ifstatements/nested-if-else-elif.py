height = int(input("Enter your height in feet: "))

if height >= 3:
    print("You can ride")
    age = int(input("Enter your age: "))
    if age < 12:
        print("pay 50sh")
    elif age <= 18:
        print("pay 100sh")
    else:
        print("pay 200sh")
else:
    print("You cannot ride")

print("Bye")

