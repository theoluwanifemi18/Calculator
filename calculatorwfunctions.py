def add(a,b):
        return a + b
        
    
def subtract(a,b):
        return a - b
        
    
    
def divide(a,b):
        return a / b
        
    
    
def multiply(a,b):
        return a * b
        
    
while True:
    first_number = int(input("Enter first number "))
    second_number = int(input("Enter second number "))

    operation = input("Enter operation ")
    
    if operation == '+':
        result = add(first_number, second_number)
        print(result)
    
    elif operation == '-':
        result = subtract(first_number, second_number)
        print(result)

    elif operation == '/':
        result = divide
        print(result)
    
    elif operation == '*':
        result = multiply(first_number, second_number)
        print(result)
    else:
        print("Invalid input")
    

    choice = input("Do you want to continue (y/n) ")
    if choice == "n":
        break