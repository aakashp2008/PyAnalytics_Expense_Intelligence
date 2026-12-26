
"""Flask web dashboard for PyAnalytics Expense Intelligence."""

from flask import (
    Flask,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

import db


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_mapping(
        SECRET_KEY="pyanalytics-development-key",
        DATABASE=str(db.DEFAULT_DB),
    )

    if test_config:
        app.config.update(test_config)

    # Initialise the configured database.
    connection = db.get_connection(app.config["DATABASE"])
    connection.close()

    def database_path():
        return current_app.config["DATABASE"]

    @app.route("/")
    def dashboard():
        records = db.get_all(database_path())
        category_totals = db.totals_by_category(database_path())

        total_spent = sum(item["amount"] for item in records)
        transaction_count = len(records)

        average_expense = (
            total_spent / transaction_count
            if transaction_count
            else 0
        )

        top_category = (
            max(category_totals, key=category_totals.get)
            if category_totals
            else "No data"
        )

        return render_template(
            "index.html",
            total_spent=total_spent,
            transaction_count=transaction_count,
            average_expense=average_expense,
            top_category=top_category,
            category_totals=category_totals,
            recent_expenses=records[-5:][::-1],
        )

    @app.route("/expenses")
    def expenses():
        month = request.args.get("month", "").strip() or None

        try:
            records = db.get_all(
                database_path(),
                month=month,
            )

        except db.ExpenseDataError as exc:
            flash(str(exc), "error")
            return redirect(url_for("expenses"))

        return render_template(
            "expenses.html",
            expenses=records,
            selected_month=month or "",
        )

    @app.route("/add", methods=["POST"])
    def add_expense():
        try:
            item = db.validate_expense(
                request.form.get("date"),
                request.form.get("category"),
                request.form.get("description"),
                request.form.get("amount"),
            )

            inserted = db.add_expense(
                item["date"],
                item["category"],
                item["description"],
                item["amount"],
                database_path(),
            )

            if inserted:
                flash(
                    "Expense added successfully.",
                    "success",
                )
            else:
                flash(
                    "This expense already exists.",
                    "warning",
                )

        except db.ExpenseDataError as exc:
            flash(str(exc), "error")

        return redirect(url_for("expenses"))

    @app.route("/delete/<int:expense_id>", methods=["POST"])
    def delete_expense(expense_id):
        deleted = db.delete_expense(
            expense_id,
            database_path(),
        )

        if deleted:
            flash(
                "Expense deleted successfully.",
                "success",
            )
        else:
            flash(
                "Expense not found.",
                "error",
            )

        return redirect(url_for("expenses"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
