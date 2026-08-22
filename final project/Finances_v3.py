import os
import json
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

    except Exception as e:
        print(f"Error loading data: {e}")
        return []
def save_data(data):
    try:
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return True

    except Exception as e:
        print(f"Error saving data: {e}")
        return False
class Transaction:

    def __init__(self, amount, category, date_str):

        if amount <= 0:
            raise ValueError(
                "ចំនួនទឹកប្រាក់ត្រូវតែធំជាង 0"
            )

        self.amount = float(amount)
        self.category = category
        self.date_str = date_str

    def get_details(self):

        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date_str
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
def predict_future_expense(expenses_list):
    if len(expenses_list) < 2:
        return (
            "ត្រូវការទិន្នន័យចំណាយយ៉ាងហោចណាស់ "
            "២ ខែដើម្បីទស្សន៍ទាយ!"
        )
    X = np.array(
        range(1, len(expenses_list) + 1)
    ).reshape(-1, 1)
    Y = np.array(expenses_list)
    model = LinearRegression()
    model.fit(X, Y)
    next_month = np.array(
        [[len(expenses_list) + 1]]
    )
    predicted_amount = model.predict(
        next_month
    )[0]
    return max(
        0,
        round(predicted_amount, 2)
    )
class FinInsightApp:
    def __init__(self, root):
        self.root = root
        self.root.title(
            "FinInsight - Personal Expense & Budget Planner"
        )
        self.root.geometry("780x620")
        self.setup_ui()
        self.load_transactions_to_table()
    def setup_ui(self):
        header = tk.Label(
            self.root,
            text="FinInsight Financial Planner",
            font=("Helvetica", 16, "bold")
        )
        header.pack(pady=10)
        form_frame = tk.LabelFrame(
            self.root,
            text="បញ្ចូលប្រតិបត្តិការ (Transaction Form)",
            font=("Helvetica", 10, "bold"),
            padx=10,
            pady=10
        )
        form_frame.pack(
            fill="x",
            padx=15,
            pady=5
        )
        tk.Label(
            form_frame,
            text="ចំនួនទឹកប្រាក់ ($):"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )
        self.entry_amount = tk.Entry(
            form_frame
        )
        self.entry_amount.grid(
            row=0,
            column=1,
            padx=5,
            pady=5
        )
        tk.Label(
            form_frame,
            text="កាតេហ្គោរី:"
        ).grid(
            row=0,
            column=2,
            sticky="w",
            pady=5
        )
        self.combo_category = ttk.Combobox(
            form_frame,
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
        self.combo_category.grid(
            row=0,
            column=3,
            padx=5,
            pady=5
        )
        tk.Label(
            form_frame,
            text="កាលបរិច្ឆេទ (YYYY-MM):"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )
        self.entry_date = tk.Entry(
            form_frame
        )
        self.entry_date.insert(
            0,
            "2026-07"
        )
        self.entry_date.grid(
            row=1,
            column=1,
            padx=5,
            pady=5
        )
        tk.Label(
            form_frame,
            text="ប្រភេទ:"
        ).grid(
            row=1,
            column=2,
            sticky="w",
            pady=5
        )
        self.combo_type = ttk.Combobox(
            form_frame,
            values=[
                "Expense",
                "Income"
            ]
        )
        self.combo_type.set(
            "Expense"
        )
        self.combo_type.grid(
            row=1,
            column=3,
            padx=5,
            pady=5
        )
        btn_add = tk.Button(
            form_frame,
            text="រក្សាទុក",
            bg="#4CAF50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.add_transaction
        )
        btn_add.grid(
            row=2,
            column=0,
            columnspan=1,
            padx=5,
            pady=10,
            sticky="we"
        )
        btn_clear = tk.Button(
            form_frame,
            text="Clear All",
            bg="#F44336",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.clear_data
        )
        btn_clear.grid(
            row=2,
            column=1,
            padx=5,
            pady=10,
            sticky="we"
        )
        btn_predict = tk.Button(
            form_frame,
            text="Predict Next Month (ML)",
            bg="#2196F3",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.run_prediction
        )
        btn_predict.grid(
            row=2,
            column=2,
            columnspan=2,
            padx=5,
            pady=10,
            sticky="we"
        )
        table_frame = tk.Frame(
            self.root
        )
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
        self.tree.heading(
            "Type",
            text="ប្រភេទ"
        )
        self.tree.heading(
            "Category",
            text="កាតេហ្គោរី"
        )
        self.tree.heading(
            "Amount",
            text="ទឹកប្រាក់ ($)"
        )
        self.tree.heading(
            "Date",
            text="កាលបរិច្ឆេទ"
        )
        self.tree.column(
            "Type",
            width=120
        )
        self.tree.column(
            "Category",
            width=150
        )
        self.tree.column(
            "Amount",
            width=120
        )
        self.tree.column(
            "Date",
            width=120
        )
        self.tree.pack(
            fill="both",
            expand=True
        )
    def add_transaction(self):
        try:
            amount = float(
                self.entry_amount.get()
            )
            category = self.combo_category.get()
            date_str = self.entry_date.get()
            t_type = self.combo_type.get()
            if amount <= 0:
                raise ValueError(
                    "ចំនួនទឹកប្រាក់ត្រូវតែធំជាង 0"
                )
            if category == "":
                raise ValueError(
                    "សូមជ្រើសរើសកាតេហ្គោរី"
                )
            if date_str == "":
                raise ValueError(
                    "សូមបញ្ចូលកាលបរិច្ឆេទ"
                )
            if t_type == "Expense":
                tx = ExpenseTransaction(
                    amount,
                    category,
                    date_str
                )
            else:
                tx = IncomeTransaction(
                    amount,
                    category,
                    date_str
                )
            current_data = load_data()
            current_data.append(
                tx.get_details()
            )
            if save_data(current_data):
                messagebox.showinfo(
                    "ជោគជ័យ",
                    "បានរក្សាទុកទិន្នន័យដោយជោគជ័យ!"
                )
                self.entry_amount.delete(
                    0,
                    tk.END
                )
                self.load_transactions_to_table()
            else:
                messagebox.showerror(
                    "Error",
                    "មិនអាចរក្សាទុកទិន្នន័យបានទេ!"
                )
        except ValueError as e:
            messagebox.showerror(
                "ខុសឆ្គង",
                f"ការបញ្ចូលទិន្នន័យមិនត្រឹមត្រូវ: {e}"
            )
    def clear_data(self):

        confirm = messagebox.askyesno(
            "បញ្ជាក់",
            "តើអ្នកពិតជាចង់លុបទិន្នន័យទាំងអស់មែនទេ?"
        )
        if not confirm:
            return
        try:
            if save_data([]):
                self.load_transactions_to_table()
                messagebox.showinfo(
                    "ជោគជ័យ",
                    "បានលុបទិន្នន័យទាំងអស់ដោយជោគជ័យ!"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "មិនអាចលុបទិន្នន័យបានទេ!"
                )
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"មានបញ្ហា: {e}"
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
                    row.get("type"),
                    row.get("category"),
                    f"${row.get('amount'):.2f}",
                    row.get("date")
                )
            )
    def run_prediction(self):

        data = load_data()
        expenses = [
            item["amount"]
            for item in data
            if item.get("type") == "Expense"
        ]
        result = predict_future_expense(
            expenses
        )
        if isinstance(result, str):
            messagebox.showwarning(
                "ការជូនដំណឹង",
                result
            )
        else:
            messagebox.showinfo(
                "ML Prediction Result",
                f"ការទស្សន៍ទាយការចំណាយសរុប "
                f"(Expense) ខែបន្ទាប់គឺ: ${result:.2f}"
            )
if __name__ == "__main__":

    root = tk.Tk()

    app = FinInsightApp(root)

    root.mainloop()