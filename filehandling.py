with open("expenses.txt", "a") as file:
    file.write("Food - 2000\n")

with open("expenses.txt", "r") as file:
    contents = file.readlines()
    for line in contents:
       print(line.strip())