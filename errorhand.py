# single error
# try:
#     number = int(input("Enter a number: "))
# except ValueError:
#     print("That's not a valid number!")



# multiple errors
try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(result)
except ValueError:
    print("That's not a number!")
except ZeroDivisionError:
    print("Can't divide by zero!")


# finaly
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid!")
finally:
    print("Program finished.")
