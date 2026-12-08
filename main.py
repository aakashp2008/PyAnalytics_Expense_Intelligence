
import csv
import os
import math
from collections import defaultdict
from datetime import datetime

APP_NAME = "PyAnalytics"
VERSION = "1.2.0"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data", "expenses.csv")


def load_expenses(path):
    """Load and validate expense records from CSV."""

    expenses = []

    try:
        with open(path, "r", encoding="utf-8-sig", newline="") as file:
            lines = (line for line in file if line.strip())
            reader = csv.DictReader(lines, skipinitialspace=True)

            if not reader.fieldnames:
                print("Error: CSV file has no column headers.")
                return []

            reader.fieldnames = [
                name.strip().lower() for name in reader.fieldnames
            ]

            required_columns = {
                "date", "category", "description", "amount"
            }

            if not required_columns.issubset(set(reader.fieldnames)):
                print(
                    "Error: CSV must contain date, category, "
                    "description and amount."
                )
                return []

            for row_number, row in enumerate(reader, start=2):
                try:
                    if not row or not any(
                        value for value in row.values() if value
                    ):
                        continue

                    date = row["date"].strip()
                    category = row["category"].strip()
                    description = row["description"].strip()
                    amount = float(row["amount"].strip())

                    datetime.strptime(date, "%Y-%m-%d")

                    if (
                        not category
                        or not description
                        or not math.isfinite(amount)
                        or amount <= 0
                    ):
                        raise ValueError("Invalid expense details")

                    expenses.append({
                        "date": date,
                        "category": category,
                        "description": description,
                        "amount": amount
                    })

                except (ValueError, AttributeError, KeyError, TypeError):
                    print(
                        f"Warning: Skipping invalid record "
                        f"at row {row_number}."
                    )

    except FileNotFoundError:
        print(f"Error: CSV file not found: {path}")

    except OSError as error:
        print(f"Error reading CSV file: {error}")

    return expenses


def total_spent(expenses):
    return sum(item["amount"] for item in expenses)


def totals_by_category(expenses):
    category_totals = defaultdict(float)

    for item in expenses:
        category_totals[item["category"]] += item["amount"]

    return dict(category_totals)


def biggest_expense(expenses):
    if not expenses:
        return None

    return max(expenses, key=lambda item: item["amount"])


def show_all_expenses(expenses):
    print("\n--------------- ALL EXPENSES ---------------")

    if not expenses:
        print("No expenses available.")
        return

    for item in expenses:
        print(
            f'{item["date"]} | '
            f'{item["category"]:<15} | '
            f'{item["description"]:<22} | '
            f'Rs. {item["amount"]:,.2f}'
        )


def show_category_totals(expenses):
    print("\n---------- CATEGORY-WISE SPENDING ----------")

    if not expenses:
        print("No expenses available.")
        return

    category_totals = totals_by_category(expenses)

    for category, amount in sorted(category_totals.items()):
        print(f"{category:<18} Rs. {amount:,.2f}")


def show_biggest_expense(expenses):
    print("\n-------------- BIGGEST EXPENSE --------------")

    item = biggest_expense(expenses)

    if not item:
        print("No expenses available.")
        return

    print(f'Date        : {item["date"]}')
    print(f'Category    : {item["category"]}')
    print(f'Description : {item["description"]}')
    print(f'Amount      : Rs. {item["amount"]:,.2f}')


def show_overall_spending(expenses):
    print("\n-------------- OVERALL SPENDING --------------")

    total = total_spent(expenses)
    average = total / len(expenses) if expenses else 0

    print(f"Number of expenses : {len(expenses)}")
    print(f"Total spent        : Rs. {total:,.2f}")
    print(f"Average expense    : Rs. {average:,.2f}")

    if expenses:
        dates = [
            datetime.strptime(item["date"], "%Y-%m-%d").date()
            for item in expenses
        ]

        active_days = len(set(dates))
        daily_average = total / active_days if active_days else 0

        print(f"Days with expenses : {active_days}")
        print(f"Average per day    : Rs. {daily_average:,.2f}")


def add_expense(expenses):
    """Add a new expense and save it permanently to CSV."""

    print("\n----------- ADD NEW EXPENSE -----------")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (Rs.): ").strip())

        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be a valid positive number.")
            return

    except ValueError:
        print("Please enter a valid numeric amount.")
        return

    new_expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    try:
        os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)

        file_is_empty = (
            not os.path.exists(CSV_FILE)
            or os.path.getsize(CSV_FILE) == 0
        )

        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["date", "category", "description", "amount"]
            )

            if file_is_empty:
                writer.writeheader()

            writer.writerow(new_expense)

        expenses.append(new_expense)

        print("\nExpense added successfully!")
        print(f"Category    : {category}")
        print(f"Description : {description}")
        print(f"Amount      : Rs. {amount:,.2f}")

    except OSError as error:
        print(f"Unable to save expense: {error}")


def search_expenses(expenses):
    """Search expenses using partial, case-insensitive matching."""

    print("\n------------- SEARCH EXPENSES -------------")

    if not expenses:
        print("No expenses available to search.")
        return

    keyword = input(
        "Enter date, category or description: "
    ).strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = [
        item for item in expenses
        if keyword in item["date"].lower()
        or keyword in item["category"].lower()
        or keyword in item["description"].lower()
    ]

    if not results:
        print("\nNo matching expenses found.")
        return

    print(f"\nFound {len(results)} matching expense(s):")
    print("-" * 85)

    for item in results:
        print(
            f'{item["date"]} | '
            f'{item["category"]:<15} | '
            f'{item["description"]:<22} | '
            f'Rs. {item["amount"]:,.2f}'
        )

    print("-" * 85)

    matching_total = sum(item["amount"] for item in results)

    print(f"Matching expenses total: Rs. {matching_total:,.2f}")


def main():
    print("\n============================================")
    print(f"       {APP_NAME} - EXPENSE INTELLIGENCE")
    print(f"                 Version {VERSION}")
    print("============================================")

    expenses = load_expenses(CSV_FILE)

    print(f"\nSuccessfully loaded {len(expenses)} expense records.")

    while True:
        print("\n--------------- MAIN MENU ---------------")
        print("1. Show all expenses")
        print("2. Category-wise spending")
        print("3. Biggest expense")
        print("4. Overall spending")
        print("5. Monthly analytics report")
        print("6. Generate visual charts")
        print("7. Export professional PDF report")
        print("8. Add a new expense")
        print("9. Search expenses")
        print("10. Exit")

        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            show_all_expenses(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            show_overall_spending(expenses)

        elif choice == "5":
            from analytics import display_monthly_summary
            display_monthly_summary(expenses)

        elif choice == "6":
            from visuals import generate_expense_charts
            generate_expense_charts(expenses)

        elif choice == "7":
            from pdf_report import generate_pdf_report
            generate_pdf_report(expenses)

        elif choice == "8":
            add_expense(expenses)

        elif choice == "9":
            search_expenses(expenses)

        elif choice == "10":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
