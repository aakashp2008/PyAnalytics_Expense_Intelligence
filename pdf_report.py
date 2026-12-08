
import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


def generate_pdf_report(expenses):
    """Generate a professional PyAnalytics financial report."""

    if not expenses:
        print("No expense records available for PDF report.")
        return

    os.makedirs(REPORTS_DIR, exist_ok=True)

    pdf_path = os.path.join(REPORTS_DIR, "PyAnalytics_Monthly_Report.pdf")

    total = sum(item["amount"] for item in expenses)
    average = total / len(expenses)

    category_totals = {}

    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + item["amount"]
        )

    highest_category = max(category_totals, key=category_totals.get)
    lowest_category = min(category_totals, key=category_totals.get)
    biggest_expense = max(expenses, key=lambda item: item["amount"])

    dates = [item["date"] for item in expenses]
    reporting_period = f"{min(dates)} to {max(dates)}"

    document = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=24,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        alignment=TA_CENTER,
        textColor=colors.grey
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#17365D"),
        spaceBefore=15,
        spaceAfter=8
    )

    story = []

    # Report heading
    story.append(Paragraph("PyAnalytics", title_style))
    story.append(
        Paragraph("EXPENSE INTELLIGENCE REPORT", subtitle_style)
    )
    story.append(Spacer(1, 15))

    story.append(
        Paragraph(f"Reporting Period: {reporting_period}", styles["Normal"])
    )
    story.append(
        Paragraph(
            f"Generated On: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            styles["Normal"]
        )
    )

    # Executive summary
    story.append(
        Paragraph("1. Executive Summary", heading_style)
    )

    summary_data = [
        ["Financial Metric", "Result"],
        ["Total Expenses", f"Rs. {total:,.2f}"],
        ["Number of Records", str(len(expenses))],
        ["Average Expense", f"Rs. {average:,.2f}"],
        ["Highest Category", highest_category],
        ["Lowest Category", lowest_category],
        ["Largest Single Expense", f"Rs. {biggest_expense['amount']:,.2f}"]
    ]

    summary_table = Table(summary_data, colWidths=[260, 220])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EEF3F8")]),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(summary_table)

    # Category analysis
    story.append(
        Paragraph("2. Category-wise Analysis", heading_style)
    )

    category_data = [
        ["Category", "Amount (Rs.)", "Share (%)"]
    ]

    for category, amount in sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        percentage = (amount / total) * 100

        category_data.append([
            category,
            f"{amount:,.2f}",
            f"{percentage:.1f}%"
        ])

    category_table = Table(
        category_data,
        colWidths=[180, 160, 140]
    )

    category_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#245B83")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(category_table)

    # Chart section
    story.append(
        Paragraph("3. Visual Analytics", heading_style)
    )

    chart_files = [
        os.path.join(REPORTS_DIR, "category_spending.png"),
        os.path.join(REPORTS_DIR, "spending_distribution.png")
    ]

    for chart_path in chart_files:
        if os.path.exists(chart_path):
            story.append(
                Image(chart_path, width=450, height=270)
            )
            story.append(Spacer(1, 12))

    # Largest expense details
    story.append(
        Paragraph("4. Largest Expense Details", heading_style)
    )

    story.append(
        Paragraph(
            f"Date: {biggest_expense['date']}<br/>"
            f"Category: {biggest_expense['category']}<br/>"
            f"Description: {biggest_expense['description']}<br/>"
            f"Amount: Rs. {biggest_expense['amount']:,.2f}",
            styles["Normal"]
        )
    )

    # Footer
    story.append(Spacer(1, 25))
    story.append(
        Paragraph(
            "Generated automatically by PyAnalytics - "
            "Expense Intelligence System.",
            subtitle_style
        )
    )

    document.build(story)

    print("\nProfessional PDF report generated successfully!")
    print(f"Saved location: {pdf_path}")


if __name__ == "__main__":
    print("Import this module from main.py to generate reports.")
