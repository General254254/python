print("Welcome To Pizza Inn")
order = input("What pizza do you want? (small(S)/medium(M)/large(L)): ")

small_pizza_price = 100
medium_pizza_price = 200
large_pizza_price = 300
pepperoni_price = 0

bill = 0

if order.lower() == "s" or order.lower() == "small":
    bill += small_pizza_price
    print(f"You have ordered a small pizza. The price is {bill} shillings.")
elif order.lower() == "m" or order.lower() == "medium":
    bill += medium_pizza_price
    print(f"You have ordered a medium pizza. The price is {bill} shillings.")
elif order.lower() == "l" or order.lower() == "large":
    bill += large_pizza_price
    print(f"You have ordered a large pizza. The price is {bill} shillings.")
else:
    print("invalid input")

add_peperoni = input("Do you want to add peperoni(yes/no): ")
if add_peperoni == 'yes' and order.lower() == "small":
    bill += 30
elif add_peperoni == 'yes' and order.lower() == "medium" or order.lower() == "large":
    bill +=50  
    
else:
    print("invalid input")

extra_cheese = input("Do you want to add extra cheese(yes/no): ")

if extra_cheese == "yes":
    bill += 20
    print(f"Total bill {bill}")

else:
     print(f"Total bill {bill}")