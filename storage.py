
import csv
import os


class ExpenseStorage:

    def __init__(self, filename="data/expenses.csv"):
        self.filename = filename

    def load_expenses(self):
        expenses = []

        if not os.path.exists(self.filename):
            return expenses

        with open(
            self.filename,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.reader(file)

            # Skip empty rows and find the actual header
            header = None

            for row in reader:
                if row and any(value.strip() for value in row):
                    header = [value.strip().lower() for value in row]
                    break

            if not header:
                return expenses

            # Read remaining expense records
            for row in reader:
                if not row or not any(value.strip() for value in row):
                    continue

                if len(row) != len(header):
                    continue

                expense = dict(zip(header, row))
                expenses.append(expense)

        return expenses

    def save_expense(self, expense):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)

        file_exists = os.path.exists(self.filename)

        with open(
            self.filename,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists or os.path.getsize(self.filename) == 0:
                writer.writerow(
                    ["date", "category", "description", "amount"]
                )

            writer.writerow([
                expense.date,
                expense.category,
                expense.description,
                expense.amount
            ])
