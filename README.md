# PyAnalytics – Expense Intelligence System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![CLI](https://img.shields.io/badge/Interface-argparse-green)
![Reports](https://img.shields.io/badge/Reports-Charts%20%7C%20PDF-orange)

A modular Python expense tracker that stores records in SQLite, imports and cleans CSV data, provides command-line operations, and generates analytics, charts, and PDF reports.

## Features

- SQLite persistence with automatic `expenses` table creation.
- Parameterised SQL (`?` placeholders) for data values.
- CSV import with required-column checks, validation, invalid-row handling, and duplicate detection.
- `argparse` subcommands for importing, adding, listing, searching, and summarising expenses.
- Monthly summaries using a parameterised `WHERE date LIKE ?` filter.
- SQL category aggregation using `GROUP BY category`.
- Existing Matplotlib charts, JSON category export, and ReportLab PDF report modules.
- Friendly one-line error messages rather than Python tracebacks for expected input and file errors.

## Project structure

```text
PyAnalytics_Expense_Intelligence/
├── main.py                 # argparse CLI
├── db.py                   # SQLite schema, queries, CSV import
├── tracker.py              # Expense and ExpenseTracker classes
├── analytics.py            # Analytics calculations
├── visuals.py              # Matplotlib charts
├── pdf_report.py           # PDF report generation
├── data/
│   └── expenses.csv        # Sample / legacy CSV data
├── reports/                # Generated report assets
├── tests/
│   └── test_db.py          # Automated database and CLI tests
├── requirements.txt
└── README.md
```

## Requirements and setup

- Python 3.10 or newer
- The built-in `sqlite3`, `csv`, `argparse`, and `datetime` modules require no installation.
- Matplotlib and ReportLab are needed only for charts and PDF reports.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Quick start

Run commands from the repository root. The database `expenses.db` is created automatically on first use and is intentionally excluded from Git so each user gets their own local data.

```bash
# See available commands
python main.py --help

# Import the included Week 2 CSV dataset
python main.py import data/expenses.csv

# Show all-time totals
python main.py summary

# Show one month's totals
python main.py summary --month 2026-11

# Add a record
python main.py add --date 2026-11-12 --category Food --description "Lunch" --amount 120

# List or search records
python main.py list
python main.py search lunch

# Optional stretch commands: delete by ID and export the database to CSV
python main.py delete 3
python main.py export --format csv --output data/backup.csv

# Optional visual and PDF outputs
python main.py charts
python main.py report
```

### Import behaviour

The importer requires `date`, `category`, `description`, and `amount` columns. It validates dates in `YYYY-MM-DD` format and requires a positive finite amount. Blank or invalid records are skipped and counted. Re-importing an identical record is safe: a unique database index prevents duplicates, and the CLI reports the number skipped as duplicates.

### Database functions

`db.py` exposes:

- `get_connection(db_path)` – connect and create the schema if needed.
- `add_expense(date, category, description, amount, db_path)` – insert one validated record.
- `get_all(db_path, month=None)` – retrieve expenses, optionally filtered by month.
- `totals_by_category(db_path, month=None)` – calculate totals with SQL `GROUP BY`.
- `import_csv(path, db_path)` – clean and import legacy CSV data.

All user-supplied SQL values are passed separately using `?` placeholders; values are never interpolated into SQL strings.

## Testing

Run the automated tests with:

```bash
python -m unittest discover -s tests -v
```

The tests use temporary SQLite databases and temporary CSV files, so they do not modify your personal `expenses.db`.

## Generated outputs

- `reports/category_spending.png`
- `reports/spending_distribution.png`
- `reports/PyAnalytics_Monthly_Report.pdf`
- `report.json` (when exported through `ExpenseTracker.export_category_report()`)

## Skills demonstrated

Python, object-oriented programming, SQLite, SQL, parameterised queries, CSV processing, data validation, exception handling, command-line interfaces, analytics, Matplotlib, and PDF reporting.

## Author

**AAKASH P** – B.Tech Information Technology Student  
GitHub: [aakashp2008](https://github.com/aakashp2008)

Repository: [PyAnalytics_Expense_Intelligence](https://github.com/aakashp2008/PyAnalytics_Expense_Intelligence)
