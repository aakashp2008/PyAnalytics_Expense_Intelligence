
import csv
import json
import math
from datetime import datetime

from storage import ExpenseStorage


class Expense:

    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return (
            f"Date: {self.date} | "
            f"Category: {self.category} | "
            f"Description: {self.description} | "
            f"Amount: ₹{self.amount:.2f}"
        )


class ExpenseTracker:

    def __init__(self, filename="data/expenses.csv"):
        self.expenses = []
        self.storage = ExpenseStorage(filename)
        self.skipped_rows = 0

    def load_expenses(self):
        self.expenses = []
        self.skipped_rows = 0

        rows = self.storage.load_expenses()

        for row in rows:
            try:
                date = row["date"].strip()
                category = row["category"].strip().title()
                description = row["description"].strip()
                amount_text = row["amount"].strip()

                if not date or not category or not description:
                    raise ValueError("Missing required field")

                datetime.strptime(date, "%Y-%m-%d")

                amount = float(amount_text)

                if not math.isfinite(amount) or amount <= 0:
                    raise ValueError("Invalid amount")

                expense = Expense(date, category, description, amount)
                self.expenses.append(expense)

            except (ValueError, TypeError, KeyError, AttributeError):
                self.skipped_rows += 1

        return self.expenses

    def add_expense(self, expense):
        self.storage.save_expense(expense)
        self.expenses.append(expense)

    def add_expense_interactive(self):

        print("\n===== ADD NEW EXPENSE =====")

        while True:
            date = input("Enter date (YYYY-MM-DD): ").strip()

            try:
                datetime.strptime(date, "%Y-%m-%d")
                break
            except ValueError:
                print("Invalid date. Use YYYY-MM-DD.")

        while True:
            category = input("Enter category: ").strip()

            if category:
                category = category.title()
                break

            print("Category cannot be empty.")

        while True:
            description = input("Enter description: ").strip()

            if description:
                break

            print("Description cannot be empty.")

        while True:
            amount_text = input("Enter amount: ").strip()

            try:
                amount = float(amount_text)

                if not math.isfinite(amount) or amount <= 0:
                    print("Amount must be a positive number.")
                    continue

                break

            except ValueError:
                print("Invalid amount. Please enter a number.")

        expense = Expense(date, category, description, amount)

        try:
            self.add_expense(expense)
            print("\nExpense added and saved successfully!")
            print(expense)

        except (OSError, csv.Error) as error:
            print("Unable to save expense:", error)

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            expense
            for expense in self.expenses
            if keyword in expense.description.lower()
        ]

    def export_category_report(self, filename="report.json"):
        category_totals = {}

        for expense in self.expenses:
            category = expense.category
            category_totals[category] = (
                category_totals.get(category, 0) + expense.amount
            )

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(category_totals, file, indent=4)

        print(f"\nCategory report exported successfully: {filename}")

        return category_totals

    def to_records(self):
        """Convert Expense objects into dictionaries for report modules."""
        return [
            {
                "date": expense.date,
                "category": expense.category,
                "description": expense.description,
                "amount": expense.amount
            }
            for expense in self.expenses
        ]

    def display_expenses(self):

        if not self.expenses:
            print("No expenses found.")
            return

        for expense in self.expenses:
            print(expense)

    def get_total_expenses(self):
        return sum(expense.amount for expense in self.expenses)


if __name__ == "__main__":

    tracker = ExpenseTracker("data/test_expenses.csv")
    tracker.load_expenses()

    print("\n===== DATA CLEANING TEST =====")
    print("Valid records:", len(tracker.expenses))
    print("Skipped records:", tracker.skipped_rows)
    print("Total spending: ₹", tracker.get_total_expenses())
