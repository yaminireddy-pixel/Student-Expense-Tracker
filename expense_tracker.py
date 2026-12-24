

import json
import os
from datetime import date

FILE = "expenses.json"
MONTHLY_BUDGET = 5000

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

expenses = load_expenses()

def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount (Rs): "))
    category = input("Category (Food/Travel/Shopping/Other): ")
    today = str(date.today())

    expenses.append({
        "name": name,
        "amount": amount,
        "category": category,
        "date": today
    })

    save_expenses()
    print("Expense added successfully!")

    monthly_total = sum(
        e["amount"] for e in expenses
        if e["date"].startswith(today[:7])
    )

    if monthly_total > MONTHLY_BUDGET:
        print("WARNING: Monthly budget exceeded!")

def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    for e in expenses:
        print(f"{e['date']} | {e['name']} | "
              f"{e['category']} | Rs.{e['amount']}")

def total_expenses():
    total = sum(e["amount"] for e in expenses)
    print(f"Total Expenses: Rs.{total}")

def monthly_report():
    month = str(date.today())[:7]
    total = sum(
        e["amount"] for e in expenses
        if e["date"].startswith(month)
    )
    print(f"Monthly Report: {month}")
    print(f"Total Spent: Rs.{total}")
    print(f"Remaining Budget: Rs.{MONTHLY_BUDGET-total}")

while True:
    print("\n===== STUDENT EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Monthly Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        monthly_report()
    elif choice == "5":
        break
    else:
        print("Invalid choice")

