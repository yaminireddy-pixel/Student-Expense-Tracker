

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date

FILE = "expenses.json"
BUDGET = 5000

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

expenses = load_data()

def save_data():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def refresh():
    for row in table.get_children():
        table.delete(row)

    for e in expenses:
        table.insert("", "end", values=(
            e["date"], e["name"],
            e["category"], e["amount"]
        ))

    month = str(date.today())[:7]
    total = sum(
        float(e["amount"]) for e in expenses
        if e["date"].startswith(month)
    )

    summary.config(
        text=f"This Month: Rs.{total:.2f} | Budget: Rs.{BUDGET}"
    )

def add_expense():
    name = name_entry.get().strip()
    amount = amount_entry.get().strip()
    category = category_box.get()

    if not name or not amount or not category:
        messagebox.showerror("Error", "Fill all fields!")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive amount!")
        return

    expenses.append({
        "name": name,
        "amount": amount,
        "category": category,
        "date": str(date.today())
    })

    save_data()
    refresh()

    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Expense added!")

def monthly_report():
    month = str(date.today())[:7]

    total = sum(
        float(e["amount"]) for e in expenses
        if e["date"].startswith(month)
    )

    remaining = BUDGET - total

    messagebox.showinfo(
        "Monthly Report",
        f"Month: {month}\n"
        f"Total Spent: Rs.{total:.2f}\n"
        f"Budget: Rs.{BUDGET}\n"
        f"Remaining: Rs.{remaining:.2f}"
    )

    if total > BUDGET:
        messagebox.showwarning(
            "Budget Alert", "Monthly budget exceeded!"
        )

root = tk.Tk()
root.title("Student Expense Tracker")
root.geometry("750x500")
root.configure(bg="#f0f4f8")

tk.Label(
    root, text="STUDENT EXPENSE TRACKER",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8"
).pack(pady=15)

form = tk.Frame(root, bg="#f0f4f8")
form.pack(pady=10)

tk.Label(form, text="Expense Name:", bg="#f0f4f8").grid(row=0, column=0)
name_entry = tk.Entry(form, width=20)
name_entry.grid(row=0, column=1, padx=5)

tk.Label(form, text="Amount (Rs):", bg="#f0f4f8").grid(row=0, column=2)
amount_entry = tk.Entry(form, width=15)
amount_entry.grid(row=0, column=3, padx=5)

tk.Label(form, text="Category:", bg="#f0f4f8").grid(row=1, column=0, pady=10)

category_box = ttk.Combobox(
    form,
    values=["Food", "Travel", "Shopping", "Education", "Other"],
    state="readonly",
    width=17
)
category_box.grid(row=1, column=1)
category_box.set("Food")

tk.Button(
    form, text="Add Expense",
    command=add_expense,
    bg="#2563eb", fg="white"
).grid(row=1, column=3, padx=5)

table = ttk.Treeview(
    root,
    columns=("Date", "Name", "Category", "Amount"),
    show="headings"
)

for col in ("Date", "Name", "Category", "Amount"):
    table.heading(col, text=col)
    table.column(col, width=150)

table.pack(pady=15, fill="both", expand=True, padx=15)

summary = tk.Label(
    root, text="Monthly Summary",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)
summary.pack(pady=5)

tk.Button(
    root, text="Monthly Report",
    command=monthly_report,
    bg="#16a34a", fg="white"
).pack(pady=5)

refresh()
root.mainloop()

