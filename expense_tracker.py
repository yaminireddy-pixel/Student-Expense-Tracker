
import json
import os

FILE = "expenses.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

expenses = load_expenses()

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    expenses.append({"name": name, "amount": amount})
    save_expenses()
    print("Expense saved!")

def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def view_expenses():
    for e in expenses:
        print(f"{e['name']} - Rs.{e['amount']}")

def total_expenses():
    print("Total: Rs.", sum(e["amount"] for e in expenses))

while True:
    print("\n1. Add Expense\n2. View Expenses\n3. Total\n4. Exit")
    choice = input("Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        break
