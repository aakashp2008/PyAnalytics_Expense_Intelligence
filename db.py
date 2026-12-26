"""SQLite persistence and CSV import for PyAnalytics."""
from __future__ import annotations

import csv
import math
from contextlib import closing
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

DEFAULT_DB = Path(__file__).resolve().parent / "expenses.db"
REQUIRED_COLUMNS = {"date", "category", "description", "amount"}


class ExpenseDataError(ValueError):
    """Raised when expense input is incomplete or invalid."""


def get_connection(db_path: str | Path = DEFAULT_DB) -> sqlite3.Connection:
    """Connect to the database and ensure the expenses table exists."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL CHECK (amount > 0),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    conn.execute(
        """CREATE UNIQUE INDEX IF NOT EXISTS uq_expense_record
           ON expenses(date, category, description, amount)"""
    )
    conn.commit()
    return conn


def validate_expense(date: Any, category: Any, description: Any, amount: Any) -> dict:
    """Apply the project's CSV cleaning rules to one expense record."""
    date = str(date or "").strip()
    category = str(category or "").strip().title()
    description = str(description or "").strip()
    amount_text = str(amount or "").strip()
    if not date or not category or not description or not amount_text:
        raise ExpenseDataError("date, category, description and amount are required")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError as exc:
        raise ExpenseDataError("date must use YYYY-MM-DD") from exc
    try:
        amount_value = float(amount_text)
    except (TypeError, ValueError) as exc:
        raise ExpenseDataError("amount must be a number") from exc
    if not math.isfinite(amount_value) or amount_value <= 0:
        raise ExpenseDataError("Amount must be a positive finite number")
    return {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount_value,
    }


def add_expense(date: str, category: str, description: str, amount: float,
                db_path: str | Path = DEFAULT_DB) -> bool:
    """Insert an expense. Return False when an identical record already exists."""
    item = validate_expense(date, category, description, amount)
    with closing(get_connection(db_path)) as conn, conn:
        cursor = conn.execute(
            """INSERT OR IGNORE INTO expenses(date, category, description, amount)
               VALUES (?, ?, ?, ?)""",
            (item["date"], item["category"], item["description"], item["amount"]),
        )
        return cursor.rowcount == 1


def get_all(db_path: str | Path = DEFAULT_DB, month: str | None = None) -> list[dict]:
    """Return all expenses, optionally filtered by YYYY-MM month."""
    with closing(get_connection(db_path)) as conn, conn:
        if month:
            if len(month) != 7 or month[4] != "-":
                raise ExpenseDataError("month must use YYYY-MM")
            try:
                datetime.strptime(month, "%Y-%m")
            except ValueError as exc:
                raise ExpenseDataError("month must be a valid YYYY-MM month") from exc
            rows = conn.execute(
                "SELECT id, date, category, description, amount FROM expenses WHERE date LIKE ? ORDER BY date, id",
                (f"{month}%",),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, date, category, description, amount FROM expenses ORDER BY date, id"
            ).fetchall()
    return [dict(row) for row in rows]


def totals_by_category(db_path: str | Path = DEFAULT_DB,
                       month: str | None = None) -> dict[str, float]:
    """Return SQL GROUP BY category totals, optionally for one month."""
    with closing(get_connection(db_path)) as conn, conn:
        if month:
            if len(month) != 7 or month[4] != "-":
                raise ExpenseDataError("month must use YYYY-MM")
            try:
                datetime.strptime(month, "%Y-%m")
            except ValueError as exc:
                raise ExpenseDataError("month must be a valid YYYY-MM month") from exc
            rows = conn.execute(
                "SELECT category, SUM(amount) AS total FROM expenses WHERE date LIKE ? GROUP BY category ORDER BY category",
                (f"{month}%",),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT category, SUM(amount) AS total FROM expenses GROUP BY category ORDER BY category"
            ).fetchall()
    return {row["category"]: float(row["total"]) for row in rows}


def import_csv(path: str | Path, db_path: str | Path = DEFAULT_DB) -> dict[str, int]:
    """Import valid CSV rows, skipping invalid rows and existing duplicates."""
    csv_path = Path(path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    imported = skipped = duplicates = 0
    try:
        with csv_path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            header = None
            # Week 2 files may contain blank lines before their header.
            for candidate in reader:
                if candidate and any(value.strip() for value in candidate):
                    header = [value.strip().lower() for value in candidate]
                    break
            if not header:
                raise ExpenseDataError("CSV is empty or has no header row")
            if len(header) != len(set(header)):
                raise ExpenseDataError("CSV contains duplicate column names")
            missing = REQUIRED_COLUMNS - set(header)
            if missing:
                raise ExpenseDataError("CSV is missing required columns: " + ", ".join(sorted(missing)))
            for values in reader:
                if not values or not any(value.strip() for value in values):
                    continue
                if len(values) != len(header):
                    skipped += 1
                    continue
                row = dict(zip(header, values))
                try:
                    item = validate_expense(row.get("date"), row.get("category"),
                                            row.get("description"), row.get("amount"))
                except ExpenseDataError:
                    skipped += 1
                    continue
                with closing(get_connection(db_path)) as conn, conn:
                    cursor = conn.execute(
                        "INSERT OR IGNORE INTO expenses(date, category, description, amount) VALUES (?, ?, ?, ?)",
                        (item["date"], item["category"], item["description"], item["amount"]),
                    )
                    if cursor.rowcount:
                        imported += 1
                    else:
                        duplicates += 1
    except (csv.Error, UnicodeError) as exc:
        raise ExpenseDataError(f"could not read CSV: {exc}") from exc
    return {"imported": imported, "duplicates": duplicates, "skipped": skipped}


def delete_expense(expense_id: int, db_path: str | Path = DEFAULT_DB) -> bool:
    """Delete an expense by its database ID."""
    with closing(get_connection(db_path)) as conn, conn:
        cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        return cursor.rowcount == 1


def export_csv(path: str | Path, db_path: str | Path = DEFAULT_DB) -> int:
    """Export all database expenses to a CSV file."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    records = get_all(db_path)
    try:
        with output.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "category", "description", "amount"])
            writer.writeheader()
            for row in records:
                writer.writerow({key: row[key] for key in writer.fieldnames})
    except OSError:
        raise
    return len(records)
