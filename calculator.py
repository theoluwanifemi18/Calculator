while True:
    first_number = int(input("Enter first number "))
    second_number = int(input("Enter second number "))

    operation = input("Enter operation ")

    
    if operation == '+':
        result = first_number + second_number
        print(result)
    elif operation == '-':
        result = first_number - second_number
        print(result)
    elif operation == '/':
        result = first_number / second_number
        print(result)
    elif operation == '*':
        result = first_number * second_number
        print(result)
    
    else:
        print("Invalid input")
    

    choice = input("Do you want to continue (y/n) ")
    if choice == "n":
        break