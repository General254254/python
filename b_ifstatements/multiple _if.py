height = int(input("Enter your height in feet: "))

bill = 0

if height >= 3:
    print("You can ride")
    age = int(input("Enter your age: "))
    if age < 12:
        print("Ticket price: 50sh")
        bill = 50
    elif age <= 18:
        print("Ticket price: 100sh")
        bill = 100
    else:
        print("Ticket price: 200sh")
        bill = 200

    want_photo = input("Do you want a photo taken? (yes/no): ")

    if want_photo.lower() == "yes":
        bill += 50
        
    print(f"Your total bill is {bill} shillings")
else:
    print("You cannot ride")
    

print("Thank you for visiting the amusement park!")

