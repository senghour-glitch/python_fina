import os
import json
import re
import tkinter as tk
from tkinter import ttk, messagebox

import numpy as np
from sklearn.linear_model import LinearRegression

FILE_PATH = "expenses.json"
def load_data():
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []
def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
class Transaction:
    def __init__(self, amount, category, date):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        self.amount = float(amount)
        self.category = category
        self.date = date
    def get_details(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date
        }
class ExpenseTransaction(Transaction):
    def get_details(self):
        data = super().get_details()
        data["type"] = "Expense"
        return data
class IncomeTransaction(Transaction):
    def get_details(self):
        data = super().get_details()
        data["type"] = "Income"
        return data
def predict_future_expense(expenses):
    if len(expenses) < 2:
        return "Need at least 2 months of expense data."
    X = np.array(range(1, len(expenses) + 1)).reshape(-1, 1)
    Y = np.array(expenses)
    model = LinearRegression()
    model.fit(X, Y)
    next_month = np.array([[len(expenses) + 1]])
    prediction = model.predict(next_month)[0]
    return round(max(0, prediction), 2)
class FinInsightApp:
    def __init__(self, root):
        self.root = root
        self.root.title(
            "FinInsight - Personal Expense & Budget Planner"
        )
        self.root.geometry("850x650")
        self.setup_ui()
        self.load_transactions_to_table()
        self.update_summary()
    def setup_ui(self):
        header = tk.Label(
            self.root,
            text="FinInsight Financial Planner",
            font=("Helvetica", 16, "bold")
        )
        header.pack(pady=10)
        self.summary_label = tk.Label(
            self.root,
            text="Income: $0 | Expense: $0 | Balance: $0",
            font=("Helvetica", 11, "bold"),
            fg="blue"
        )
        self.summary_label.pack(pady=5)
        form = tk.LabelFrame(
            self.root,
            text="Transaction Form",
            padx=10,
            pady=10
        )
        form.pack(fill="x", padx=15)
        tk.Label(
            form,
            text="Amount ($):"
        ).grid(row=0, column=0)

        self.entry_amount = tk.Entry(form)
        self.entry_amount.grid(row=0, column=1)
        tk.Label(
            form,
            text="Category:"
        ).grid(row=0, column=2)
        self.combo_category = ttk.Combobox(
            form,
            values=[
                "Food",
                "Rent",
                "Utilities",
                "Salary",
                "Entertainment",
                "Other"
            ]
        )
        self.combo_category.set("Food")
        self.combo_category.grid(row=0, column=3)
        tk.Label(
            form,
            text="Date (YYYY-MM):"
        ).grid(row=1, column=0)

        self.entry_date = tk.Entry(form)
        self.entry_date.insert(0, "2026-07")
        self.entry_date.grid(row=1, column=1)
        tk.Label(
            form,
            text="Type:"
        ).grid(row=1, column=2)

        self.combo_type = ttk.Combobox(
            form,
            values=["Expense", "Income"]
        )
        self.combo_type.set("Expense")
        self.combo_type.grid(row=1, column=3)
        tk.Button(
            form,
            text="Save",
            bg="green",
            fg="white",
            command=self.add_transaction
        ).grid(row=2, column=1, pady=10)
        tk.Button(
            form,
            text="Predict ML",
            bg="blue",
            fg="white",
            command=self.run_prediction
        ).grid(row=2, column=2)
        tk.Button(
            form,
            text="Clear Data",
            bg="red",
            fg="white",
            command=self.clear_data
        ).grid(row=2, column=3)
        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )
        columns = (
            "Type",
            "Category",
            "Amount",
            "Date"
        )
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(
            yscrollcommand=scrollbar.set
        )
        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )
        scrollbar.pack(
            side="right",
            fill="y"
        )
    def update_summary(self):
        data = load_data()
        income = sum(
            item["amount"]
            for item in data
            if item["type"] == "Income"
        )
        expense = sum(
            item["amount"]
            for item in data
            if item["type"] == "Expense"
        )
        balance = income - expense
        self.summary_label.config(
            text=f"Income: ${income:.2f} | "
                 f"Expense: ${expense:.2f} | "
                 f"Balance: ${balance:.2f}"
        )
    def add_transaction(self):
        try:
            amount = float(
                self.entry_amount.get()
            )
            category = self.combo_category.get()
            date = self.entry_date.get()
            if not re.match(
                    r"^\d{4}-\d{2}$",
                    date):
                raise ValueError(
                    "Date must be YYYY-MM"
                )
            transaction_type = self.combo_type.get()
            if transaction_type == "Expense":
                tx = ExpenseTransaction(
                    amount,
                    category,
                    date
                )
            else:
                tx = IncomeTransaction(
                    amount,
                    category,
                    date
                )
            data = load_data()
            data.append(
                tx.get_details()
            )
            save_data(data)
            self.entry_amount.delete(
                0,
                tk.END
            )
            self.load_transactions_to_table()
            self.update_summary()
            messagebox.showinfo(
                "Success",
                "Transaction Saved!"
            )
        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e)
            )
    def load_transactions_to_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        data = load_data()
        for row in data:
            self.tree.insert(
                "",
                "end",
                values=(
                    row["type"],
                    row["category"],
                    f"${row['amount']}",
                    row["date"]
                )
            )
    def run_prediction(self):
        data = load_data()
        monthly = {}
        for item in data:
            if item["type"] == "Expense":
                month = item["date"]
                monthly[month] = (
                    monthly.get(month, 0)
                    + item["amount"]
                )
        expenses = list(
            monthly.values()
        )
        result = predict_future_expense(
            expenses
        )
        if isinstance(
                result,
                str):
            messagebox.showwarning(
                "Warning",
                result
            )
        else:
            messagebox.showinfo(
                "Prediction",
                f"Predicted Expense "
                f"for Next Month:\n"
                f"${result}"
            )
    def clear_data(self):
        if messagebox.askyesno(
                "Confirm",
                "Delete all data?"):
            save_data([])
            self.load_transactions_to_table()
            self.update_summary()
if __name__ == "__main__":
    root = tk.Tk()
    app = FinInsightApp(root)
    root.mainloop()