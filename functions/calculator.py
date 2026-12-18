import os
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

operations_dict = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    number1 = float(input("Enter first number: "))
    for operation in operations_dict:
        print(operation)
    continue_flag = True
    while continue_flag:
        op_symbol = input("Enter operation: ")
        number2 = float(input("Enter second number: "))

        calculator_function = operations_dict[op_symbol]

        output = calculator_function(number1, number2)
        print(f"{number1} {op_symbol} {number2} = {output}")

        should_continue = input(f"Press Enter 'y' to continue calculation with {output} or 'n' to start a new calculation or 'x' exit").lower()
        if should_continue == "y":
            number1 = output
        elif should_continue == "n":
            continue_flag = False
            os.system("clear")
            calculator()
        else:
            continue_flag = False
            print("Thank you for using this program")

calculator()