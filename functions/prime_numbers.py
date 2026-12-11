import math
number = int(input("Enter a number: "))
def check_prime(n):
    if n > 1:

        is_prime = True
        for i in range(2,int(math.sqrt(n)) + 1):
            if n % i == 0:
                is_prime = False

        if is_prime == True:
            print("Prime number")
        else:
            print("Not a prime number")
    else:
        print("Not a prime number")


check_prime(number)