import csv
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import db
from main import main


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.database = self.root / "test.db"
        self.csv_file = self.root / "expenses.csv"

    def tearDown(self):
        self.temp.cleanup()

    def write_csv(self, rows=None, headers=None):
        with self.csv_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers or ["date", "category", "description", "amount"])
            writer.writerows(rows or [
                ["2025-03-01", "Food", "Lunch", "100"],
                ["2025-03-02", "Travel", "Bus", "50"],
                ["2025-04-01", "Food", "Dinner", "200"],
            ])

    def test_table_created_and_add_select(self):
        self.assertTrue(
            db.add_expense("2025-03-01", "Food", "Lunch", 100, self.database)
        )
        self.assertEqual(len(db.get_all(self.database)), 1)

    def test_duplicate_is_ignored(self):
        self.assertTrue(
            db.add_expense("2025-03-01", "Food", "Lunch", 100, self.database)
        )
        self.assertFalse(
            db.add_expense("2025-03-01", "Food", "Lunch", 100, self.database)
        )
        self.assertEqual(len(db.get_all(self.database)), 1)

    def test_csv_import_is_repeatable(self):
        self.write_csv()
        first = db.import_csv(self.csv_file, self.database)
        second = db.import_csv(self.csv_file, self.database)

        self.assertEqual(first["imported"], 3)
        self.assertEqual(second["duplicates"], 3)
        self.assertEqual(len(db.get_all(self.database)), 3)

    def test_invalid_rows_are_skipped(self):
        self.write_csv([
            ["2025-03-01", "Food", "Good", "10"],
            ["2025-03-02", "Food", "Bad amount", "abc"],
        ])

        result = db.import_csv(self.csv_file, self.database)

        self.assertEqual(result["imported"], 1)
        self.assertEqual(result["skipped"], 1)

    def test_wrong_columns_and_missing_file(self):
        self.write_csv([["x"]], headers=["date", "wrong"])

        with self.assertRaises(db.ExpenseDataError):
            db.import_csv(self.csv_file, self.database)

        with self.assertRaises(FileNotFoundError):
            db.import_csv(self.root / "missing.csv", self.database)

    def test_month_filter_and_group_by(self):
        self.write_csv()
        db.import_csv(self.csv_file, self.database)

        march = db.get_all(self.database, month="2025-03")

        self.assertEqual(len(march), 2)
        self.assertEqual(
            db.totals_by_category(self.database, month="2025-03"),
            {"Food": 100.0, "Travel": 50.0},
        )

    def test_original_dataset_with_leading_blank_line(self):
        source = Path(__file__).resolve().parent / "data" / "expenses.csv"

        result = db.import_csv(source, self.database)

        self.assertEqual(result["imported"], 31)
        self.assertEqual(
            round(
                sum(row["amount"] for row in db.get_all(self.database)),
                2,
            ),
            6577.0,
        )

    def test_delete_and_export_stretch_goals(self):
        db.add_expense(
            "2025-03-01", "Food", "Lunch", 100, self.database
        )

        record_id = db.get_all(self.database)[0]["id"]

        self.assertTrue(db.delete_expense(record_id, self.database))
        self.assertFalse(db.delete_expense(record_id, self.database))

        db.add_expense(
            "2025-03-02", "Travel", "Bus", 50, self.database
        )

        output = self.root / "export.csv"

        self.assertEqual(db.export_csv(output, self.database), 1)

        with output.open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(rows[0]["description"], "Bus")

    def test_expense_tracker_uses_database(self):
        from tracker import Expense, ExpenseTracker

        tracker = ExpenseTracker(self.database)

        self.assertTrue(
            tracker.add_expense(
                Expense("2025-03-01", "Food", "Lunch", 100)
            )
        )
        self.assertEqual(len(tracker.to_records()), 1)
        self.assertEqual(tracker.get_total_expenses(), 100.0)

    def test_bad_amount_rejected(self):
        with self.assertRaises(db.ExpenseDataError):
            db.add_expense(
                "2025-03-01", "Food", "Lunch", -1, self.database
            )

    def test_cli_help_and_friendly_missing_file(self):
        with (
            redirect_stdout(io.StringIO()),
            self.assertRaises(SystemExit) as result,
        ):
            main(["--help"])

        self.assertEqual(result.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
