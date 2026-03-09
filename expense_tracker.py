import csv

file_name = "expenses.csv"

def add_expense(date, name, amount):
    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, name, amount])

def view_expenses():
    with open(file_name, "r") as file:
        reader = csv.reader(file)
        print("\n--- Expenses ---")
        for row in reader:
            print(row[0], "-", row[1], "-", row[2])

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        date = input("Enter date: ")
        name = input("Enter expense name: ")
        amount = input("Enter amount: ")
        add_expense(date, name, amount)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        break

    else:
        print("Invalid choice")