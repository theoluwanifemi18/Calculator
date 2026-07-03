def add_expenses(description, amount):
    with open("expense.txt", "a") as file:
        file.write(f"{description} - {amount}\n")
        
        
def view_expenses():
    with open("expense.txt", "r") as file:
        contents = file.readlines()
        for line in contents:
            print(line.strip())

        

add_expenses("Electricity", "12000")
add_expenses("Clothing", "7300")
view_expenses()