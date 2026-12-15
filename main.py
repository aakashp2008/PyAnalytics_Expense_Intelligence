
import os
from datetime import datetime

from tracker import ExpenseTracker
from analytics import display_monthly_summary
from visuals import generate_expense_charts
from pdf_report import generate_pdf_report


APP_NAME = "PyAnalytics"
VERSION = "1.2.0"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data", "expenses.csv")


def total_spent(expenses):
    return sum(item["amount"] for item in expenses)


def totals_by_category(expenses):
    category_totals = {}

    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + item["amount"]
        )

    return category_totals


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


def search_expenses(expenses):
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

    matching_total = total_spent(results)
    print(f"Matching expenses total: Rs. {matching_total:,.2f}")


def main():

    print("\n============================================")
    print(f"       {APP_NAME} - EXPENSE INTELLIGENCE")
    print(f"                 Version {VERSION}")
    print("============================================")

    tracker = ExpenseTracker(CSV_FILE)
    tracker.load_expenses()

    expenses = tracker.to_records()

    print(f"\nSuccessfully loaded {len(expenses)} expense records.")

    if tracker.skipped_rows:
        print(f"Skipped invalid records: {tracker.skipped_rows}")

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

        choice = input("\nEnter your choice (1-10): ").strip()

        # Refresh dictionary records before each operation.
        expenses = tracker.to_records()

        if choice == "1":
            show_all_expenses(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            show_overall_spending(expenses)

        elif choice == "5":
            display_monthly_summary(expenses)

        elif choice == "6":
            generate_expense_charts(expenses)

        elif choice == "7":
            generate_pdf_report(expenses)

        elif choice == "8":
            tracker.add_expense_interactive()

        elif choice == "9":
            search_expenses(expenses)

        elif choice == "10":
            print("\nThank you for using PyAnalytics!")
            print("Exiting application...")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
