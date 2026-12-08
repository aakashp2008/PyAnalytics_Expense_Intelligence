
def get_monthly_summary(expenses):
    """Calculate important monthly expense statistics."""

    total = sum(item["amount"] for item in expenses)

    category_totals = {}

    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + item["amount"]
        )

    highest_category = max(category_totals, key=category_totals.get)
    lowest_category = min(category_totals, key=category_totals.get)

    highest_amount = max(item["amount"] for item in expenses)
    lowest_amount = min(item["amount"] for item in expenses)

    return {
        "total": total,
        "category_totals": category_totals,
        "highest_category": highest_category,
        "lowest_category": lowest_category,
        "highest_expense": highest_amount,
        "lowest_expense": lowest_amount,
        "category_percentages": {
            category: (amount / total) * 100
            for category, amount in category_totals.items()
        }
    }


def display_monthly_summary(expenses):
    """Display a professional monthly analytics report."""

    if not expenses:
        print("No expense data available.")
        return

    summary = get_monthly_summary(expenses)

    print("\n============================================")
    print("       PYANALYTICS MONTHLY REPORT")
    print("============================================")

    print(f'\nTotal Spending       : Rs. {summary["total"]:,.2f}')
    print(f'Highest Category     : {summary["highest_category"]}')
    print(f'Lowest Category      : {summary["lowest_category"]}')
    print(f'Highest Single Spend : Rs. {summary["highest_expense"]:,.2f}')
    print(f'Lowest Single Spend  : Rs. {summary["lowest_expense"]:,.2f}')

    print("\n---------- SPENDING DISTRIBUTION ----------")

    for category, amount in sorted(
        summary["category_totals"].items(),
        key=lambda item: item[1],
        reverse=True
    ):
        percentage = summary["category_percentages"][category]

        print(
            f"{category:<18} "
            f"Rs. {amount:>9,.2f} "
            f"({percentage:>5.1f}%)"
        )

    print("\n============================================")
