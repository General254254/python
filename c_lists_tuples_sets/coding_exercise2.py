import random
names = input("Enter your names seperated by a comma: ")
pay = names.split(",")

#k = random.randint(0,len(pay)-1)
#payer = pay[k]

payer = random.choice(pay)

print(f"The bill will be paid by {payer}")