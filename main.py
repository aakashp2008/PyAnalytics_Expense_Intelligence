"""Command-line interface for PyAnalytics Expense Intelligence."""
import argparse
import sys
from pathlib import Path

import db
from analytics import display_monthly_summary
from tracker import Expense, ExpenseTracker


def build_parser():
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Track expenses, import CSV data, and generate spending summaries.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    imp = sub.add_parser("import", help="Import expenses from a CSV file")
    imp.add_argument("path", help="Path to the source CSV file")

    summary = sub.add_parser("summary", help="Show total and category-wise spending")
    summary.add_argument("--month", help="Filter by month in YYYY-MM format")

    add = sub.add_parser("add", help="Add one expense to the database")
    add.add_argument("--date", required=True, help="Expense date (YYYY-MM-DD)")
    add.add_argument("--category", required=True, help="Expense category")
    add.add_argument("--description", required=True, help="Expense description")
    add.add_argument("--amount", required=True, type=float, help="Positive expense amount")

    delete = sub.add_parser("delete", help="Delete an expense by its database ID")
    delete.add_argument("id", type=int, help="Expense ID shown by the list command")

    export = sub.add_parser("export", help="Export saved expenses to CSV")
    export.add_argument("--format", choices=["csv"], default="csv", help="Export format")
    export.add_argument("--output", default="data/expenses_export.csv", help="Output CSV path")

    sub.add_parser("list", help="List all saved expenses")
    search = sub.add_parser("search", help="Search by date, category, or description")
    search.add_argument("keyword")
    charts = sub.add_parser("charts", help="Generate spending charts")
    report = sub.add_parser("report", help="Generate the PDF analytics report")
    return parser


def print_summary(month=None):
    records = db.get_all(month=month)
    if not records:
        print(f"No expenses found{f' for {month}' if month else ''}.")
        return
    total = sum(row["amount"] for row in records)
    print("\nPYANALYTICS EXPENSE SUMMARY")
    if month:
        print(f"Month: {month}")
    print(f"Number of expenses : {len(records)}")
    print(f"Total spent        : ₹{total:,.2f}")
    print("\nCategory-wise spending")
    for category, amount in db.totals_by_category(month=month).items():
        print(f"{category:<18} ₹{amount:,.2f}")


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "import":
            result = db.import_csv(args.path)
            print("CSV import completed.")
            print(f"Imported: {result['imported']} | Duplicates: {result['duplicates']} | Skipped: {result['skipped']}")
        elif args.command == "summary":
            print_summary(args.month)
        elif args.command == "add":
            inserted = db.add_expense(args.date, args.category, args.description, args.amount)
            print("Expense added successfully." if inserted else "Duplicate expense skipped; no new row added.")
        elif args.command == "delete":
            if db.delete_expense(args.id):
                print(f"Expense {args.id} deleted successfully.")
            else:
                print(f"No expense found with ID {args.id}.")
        elif args.command == "export":
            count = db.export_csv(args.output)
            print(f"Exported {count} expense(s) to {args.output}.")
        elif args.command == "list":
            records = db.get_all()
            if not records:
                print("No expenses found.")
            for row in records:
                print(f"{row['id']:>4} | {row['date']} | {row['category']:<15} | {row['description']:<25} | ₹{row['amount']:,.2f}")
        elif args.command == "search":
            tracker = ExpenseTracker()
            matches = tracker.search_expenses(args.keyword)
            if not matches:
                print("No matching expenses found.")
            for expense in matches:
                print(expense)
        elif args.command in {"charts", "report"}:
            records = db.get_all()
            if not records:
                print("No expenses available. Import or add expenses first.")
                return 0
            if args.command == "charts":
                from visuals import generate_expense_charts
                generate_expense_charts(records)
            else:
                from pdf_report import generate_pdf_report
                generate_pdf_report(records)
        return 0
    except (db.ExpenseDataError, FileNotFoundError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        # Keep CLI failures friendly while preserving a useful message.
        print(f"Error: operation could not be completed ({exc}).", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
