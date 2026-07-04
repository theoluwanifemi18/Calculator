import datetime
print(datetime.datetime.now())
from calculator_functions import add, subtract, divide, multiply
while True:
    try:
        first_number = int(input("Enter first number "))
        second_number = int(input("Enter second number "))
    except ValueError:
        print("Omo you no get am clear")
        continue

    operation = input("Enter operation ")
    
    if operation == '+':
        result = add(first_number, second_number)
        print(result)
    
    elif operation == '-':
        result = subtract(first_number, second_number)
        print(result)

    elif operation == '/':
        result = divide(first_number, second_number)
        print(result)
    
    elif operation == '*':
        result = multiply(first_number, second_number)
        print(result)
    else:
        print("Invalid input")
    

    choice = input("Do you want to continue (y/n) ")
    if choice == "n":
        break 



import datetime
print(datetime.datetime.now())
