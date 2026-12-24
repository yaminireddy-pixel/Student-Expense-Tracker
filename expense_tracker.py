

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from datetime import date
import matplotlib.pyplot as plt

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
        text=f"Monthly Spending: Rs.{total:.2f} | Budget: Rs.{BUDGET}"
    )

def add_expense():
    name = name_entry.get().strip()
    amount = amount_entry.get().strip()
    category = category_box.get()

    if not name or not amount or not category:
        messagebox.showerror("Error", "Please fill all fields!")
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

    messagebox.showinfo("Success", "Expense added successfully!")

    month = str(date.today())[:7]
    total = sum(
        float(e["amount"]) for e in expenses
        if e["date"].startswith(month)
    )

    if total > BUDGET:
        messagebox.showwarning("Budget Alert", "Monthly budget exceeded!")

def view_expenses():
    refresh()

def total_expenses():
    total = sum(float(e["amount"]) for e in expenses)
    messagebox.showinfo("Total Expenses", f"Total: Rs.{total:.2f}")

def monthly_report():
    month = str(date.today())[:7]
    monthly = [e for e in expenses if e["date"].startswith(month)]

    total = sum(float(e["amount"]) for e in monthly)
    remaining = BUDGET - total

    messagebox.showinfo(
        "Monthly Report",
        f"Month: {month}\n"
        f"Total Spent: Rs.{total:.2f}\n"
        f"Budget: Rs.{BUDGET}\n"
        f"Remaining: Rs.{remaining:.2f}"
    )

def export_report():
    filename = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")],
        title="Save Expense Report"
    )

    if not filename:
        return

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Name", "Category", "Amount"])

        for e in expenses:
            writer.writerow([
                e["date"], e["name"],
                e["category"], e["amount"]
            ])

    messagebox.showinfo("Export", "Report exported successfully!")

def show_chart():
    totals = {}

    for e in expenses:
        category = e["category"]
        totals[category] = totals.get(category, 0) + float(e["amount"])

    if not totals:
        messagebox.showwarning("No Data", "Add expenses first!")
        return

    plt.figure(figsize=(7, 7))
    plt.pie(
        totals.values(),
        labels=totals.keys(),
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Expense Distribution by Category")
    plt.show()

root = tk.Tk()
root.title("Student Expense Tracker - Professional Edition")
root.geometry("850x600")
root.configure(bg="#f0f4f8")

tk.Label(
    root,
    text="STUDENT EXPENSE TRACKER",
    font=("Arial", 20, "bold"),
    bg="#f0f4f8",
    fg="#1e3a8a"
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
    values=["Food", "Travel", "Shopping", "Education", "Bills", "Other"],
    state="readonly",
    width=17
)
category_box.grid(row=1, column=1)
category_box.set("Food")

tk.Button(
    form,
    text="Add Expense",
    command=add_expense,
    bg="#2563eb",
    fg="white"
).grid(row=1, column=3, padx=5)

table = ttk.Treeview(
    root,
    columns=("Date", "Name", "Category", "Amount"),
    show="headings"
)

for col in ("Date", "Name", "Category", "Amount"):
    table.heading(col, text=col)
    table.column(col, width=180)

table.pack(pady=15, fill="both", expand=True, padx=15)

summary = tk.Label(
    root,
    text="Monthly Summary",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)
summary.pack(pady=8)

buttons = tk.Frame(root, bg="#f0f4f8")
buttons.pack(pady=10)

tk.Button(buttons, text="View Expenses", command=view_expenses).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="Total Expenses", command=total_expenses).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="Monthly Report", command=monthly_report).grid(row=0, column=2, padx=5)
tk.Button(buttons, text="Export CSV", command=export_report, bg="#7c3aed", fg="white").grid(row=0, column=3, padx=5)
tk.Button(buttons, text="Expense Pie Chart", command=show_chart, bg="#16a34a", fg="white").grid(row=0, column=4, padx=5)

refresh()
root.mainloop()

