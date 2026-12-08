
import os
import matplotlib.pyplot as plt
from collections import defaultdict


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


def generate_expense_charts(expenses):
    """Generate professional expense analytics charts."""

    if not expenses:
        print("No expense data available for charts.")
        return

    os.makedirs(REPORTS_DIR, exist_ok=True)

    category_totals = defaultdict(float)

    for item in expenses:
        category_totals[item["category"]] += item["amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    # 1. Category-wise bar chart
    plt.figure(figsize=(10, 6))
    bars = plt.bar(categories, amounts)

    plt.title("PyAnalytics - Category-wise Spending", fontsize=15)
    plt.xlabel("Expense Category")
    plt.ylabel("Amount (Rs.)")
    plt.xticks(rotation=25)
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, amount in zip(bars, amounts):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"Rs. {amount:.0f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    bar_path = os.path.join(REPORTS_DIR, "category_spending.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()

    # 2. Category-wise pie chart
    plt.figure(figsize=(8, 8))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.8
    )

    plt.title("PyAnalytics - Spending Distribution", fontsize=15)
    plt.tight_layout()

    pie_path = os.path.join(REPORTS_DIR, "spending_distribution.png")
    plt.savefig(pie_path, dpi=300)
    plt.close()

    print("\nVisual reports generated successfully!")
    print(f"Bar chart: {bar_path}")
    print(f"Pie chart: {pie_path}")
