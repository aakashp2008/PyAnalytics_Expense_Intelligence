"""Expense domain classes backed by SQLite."""
import json
from datetime import datetime

import db


class Expense:
    def __init__(self, date, category, description, amount, expense_id=None):
        self.id = expense_id
        self.date = date
        self.category = category
        self.description = description
        self.amount = float(amount)

    def __str__(self):
        return (f"Date: {self.date} | Category: {self.category} | "
                f"Description: {self.description} | Amount: ₹{self.amount:.2f}")


class ExpenseTracker:
    def __init__(self, db_path=None):
        self.db_path = db_path or db.DEFAULT_DB
        self.expenses = []
        self.skipped_rows = 0
        db.get_connection(self.db_path).close()

    def load_expenses(self):
        self.expenses = [Expense(row["date"], row["category"], row["description"],
                                 row["amount"], row["id"])
                         for row in db.get_all(self.db_path)]
        return self.expenses

    def add_expense(self, expense):
        inserted = db.add_expense(expense.date, expense.category, expense.description,
                                  expense.amount, self.db_path)
        if inserted:
            self.load_expenses()
        return inserted

    def add_expense_interactive(self):
        print("\n===== ADD NEW EXPENSE =====")
        date = input("Enter date (YYYY-MM-DD): ").strip()
        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()
        amount = input("Enter amount: ").strip()
        item = db.validate_expense(date, category, description, amount)
        expense = Expense(**item)
        if self.add_expense(expense):
            print("Expense added successfully.")
        else:
            print("This identical expense already exists; no duplicate was added.")

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()
        return [expense for expense in self.load_expenses()
                if keyword and (keyword in expense.date.lower()
                                or keyword in expense.category.lower()
                                or keyword in expense.description.lower())]

    def export_category_report(self, filename="report.json"):
        totals = db.totals_by_category(self.db_path)
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(totals, file, indent=4)
        return totals

    def to_records(self):
        return [{"id": e.id, "date": e.date, "category": e.category,
                 "description": e.description, "amount": e.amount}
                for e in self.load_expenses()]

    def display_expenses(self):
        records = self.to_records()
        if not records:
            print("No expenses found.")
        for item in records:
            print(Expense(item["date"], item["category"], item["description"], item["amount"], item["id"]))

    def get_total_expenses(self):
        return sum(item["amount"] for item in self.to_records())
