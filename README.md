# 💰 PyAnalytics – Expense Intelligence System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Storage-CSV-green" alt="CSV">
  <img src="https://img.shields.io/badge/Visualization-Matplotlib-orange" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Reports-PDF-red" alt="PDF">
  <img src="https://img.shields.io/badge/Architecture-Modular-purple" alt="Modular Architecture">
</p>

<p align="center">
  **Transform everyday expenses into meaningful financial insights.**
</p>

PyAnalytics is a Python-based expense management and financial analytics application that helps users record, organize, analyze, and understand their spending patterns through data processing, visualizations, intelligent search, and professional PDF reports.

---

## 📌 Overview

Managing expenses is not just about recording transactions. Understanding where money goes is equally important.

**PyAnalytics – Expense Intelligence System** transforms ordinary expense records into meaningful financial insights through a menu-driven Python application.

The application combines object-oriented programming, CSV file handling, data validation, analytics, visualization, and automated report generation.

## 🚀 Key Features

### 1. Expense Management
- Add new expense records.
- Validate dates, categories, descriptions, and amounts.
- Save expenses permanently in CSV format.
- Load previously saved records.

### 2. Expense Tracking
- Display all recorded expenses.
- View transaction details.
- Calculate total expenditure.
- Identify the largest individual expense.

### 3. Category-wise Analytics
- Calculate spending for each category.
- Compare expenditure across categories.
- Identify the highest and lowest spending categories.

### 4. Monthly Analytics Report
Generate a spending summary containing:
- Total expenditure.
- Category-wise spending.
- Highest and lowest spending categories.
- Largest and smallest individual expenses.
- Category spending percentages.

### 5. Data Visualization
Generate charts using Matplotlib:
- Category Spending Chart.
- Spending Distribution Chart.

Generated charts are saved in the `reports/` directory.

### 6. Professional PDF Reports
Generate structured PDF reports using ReportLab, including:
- Executive spending summary.
- Category-wise analysis.
- Expense statistics.
- Visual charts.
- Largest expense details.

Output: `reports/PyAnalytics_Monthly_Report.pdf`

### 7. Intelligent Expense Search
Search expense records using:
- Date.
- Category.
- Description.

Supports partial keyword matching, case-insensitive searches, multiple results, and matching expense totals.

### 8. CSV Data Cleaning
- Skip blank rows.
- Remove unnecessary whitespace.
- Validate expense amounts.
- Reject invalid or incomplete expense records.
- Track invalid records detected by the expense tracker.

### 9. JSON Report Export
Export category-wise spending totals into a JSON report.

Output: `report.json`

---

## 🏗️ Project Architecture

PyAnalytics follows a modular architecture that separates application logic, data storage, expense management, analytics, and reporting.

| Module | Responsibility |
|---|---|
| `main.py` | Application menu and user interaction |
| `tracker.py` | Expense and ExpenseTracker classes |
| `storage.py` | CSV reading and writing |
| `analytics.py` | Financial calculations and summaries |
| `visuals.py` | Chart generation using Matplotlib |
| `pdf_report.py` | Professional PDF report generation |

### Application Workflow

```text
             Expense CSV Data
                    |
                    v
              Storage Module
                    |
                    v
              ExpenseTracker
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Expense  Analytics   Search
      Management Analysis
          |         |
          +----+----+
               |
               v
        Output Generation
               |
       +-------+-------+
       |       |       |
       v       v       v
      CSV    Charts   PDF
             Reports Reports
```

---

## 📂 Project Structure

```text
PyAnalytics_Expense_Intelligence/
│
├── main.py
├── tracker.py
├── storage.py
├── analytics.py
├── visuals.py
├── pdf_report.py
├── README.md
├── .gitignore
│
├── data/
│   └── expenses.csv
│
└── reports/
    ├── category_spending.png
    ├── spending_distribution.png
    └── PyAnalytics_Monthly_Report.pdf
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OOP | Expense and tracker classes |
| CSV | Persistent expense storage |
| JSON | Category report export |
| Matplotlib | Data visualization |
| ReportLab | PDF report generation |
| Datetime | Date validation and processing |
| OS | File and directory management |
| Math | Numeric validation |

---

## 💻 Requirements

- Python 3.x
- Visual Studio Code, PyCharm, or another Python-compatible editor
- Command Prompt or PowerShell

### Required Libraries

- Matplotlib
- ReportLab

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aakashp2008/PyAnalytics_Expense_Intelligence.git
```

### 2. Navigate to the Project

```bash
cd PyAnalytics_Expense_Intelligence
```

### 3. Install Dependencies

```bash
py -m pip install matplotlib reportlab
```

### 4. Run the Application

```bash
py main.py
```

---

## ▶️ Application Menu

The application provides ten menu-driven operations.

```text
============================================
       PyAnalytics - EXPENSE INTELLIGENCE
============================================

1. Show all expenses
2. Category-wise spending
3. Biggest expense
4. Overall spending
5. Monthly analytics report
6. Generate visual charts
7. Export professional PDF report
8. Add a new expense
9. Search expenses
10. Exit

Enter your choice (1-10):
```

---

## 💾 Data Storage

Expense records are stored locally in:

```text
data/expenses.csv
```

### Sample CSV Data

```csv
date,category,description,amount
2026-11-01,Food,Breakfast,80
2026-11-02,Transport,College Bus,40
2026-11-03,Education,Python Course,499
2026-11-04,Food,Lunch,120
2026-11-05,Shopping,Notebook,150
```

The application uses CSV files for persistent storage without requiring an external database.

---

## 📊 Generated Reports

| Report | Output File |
|---|---|
| Category Spending Chart | `category_spending.png` |
| Spending Distribution Chart | `spending_distribution.png` |
| PDF Analytics Report | `PyAnalytics_Monthly_Report.pdf` |
| Category Totals | `report.json` |

Generated visual and PDF reports are stored in the `reports/` directory. The JSON export uses its configured output filename.

---

## 🔐 Data Validation

PyAnalytics includes validation to improve data reliability.

Validation covers:
- Required expense fields.
- Date format validation.
- Non-empty categories and descriptions.
- Numeric amount validation.
- Positive expense values.
- Finite numeric values.
- Invalid CSV records.

---

## 🧠 Skills Demonstrated

- Python Programming
- Object-Oriented Programming
- File Handling
- CSV and JSON Processing
- Data Validation and Cleaning
- Modular Programming
- Data Structures
- Financial Data Analysis
- Data Visualization
- Matplotlib
- ReportLab
- Search and Filtering
- Problem Solving
- Software Development

---

## 🔮 Future Enhancements

Potential improvements include:

- SQLite database integration.
- Interactive web dashboard.
- Budget planning and tracking.
- Monthly budget alerts.
- Income and expense comparison.
- Spending trend analysis.
- Financial forecasting.
- Recurring expense detection.
- Automated unit testing.

---

## 🌍 Real-World Application

PyAnalytics demonstrates how Python can transform basic financial records into useful spending insights.

The project provides a foundation for a personal finance platform that could help users understand spending habits, compare expenses, monitor budgets, and make informed financial decisions.

---

## 📌 Resume Project Description

**PyAnalytics – Expense Intelligence System**

Developed a modular Python-based expense management and analytics application using Object-Oriented Programming, CSV and JSON processing, Matplotlib, and ReportLab. Implemented expense tracking, data validation, category-wise analytics, keyword-based search, data visualization, persistent storage, and automated PDF report generation.

---

## 👨‍💻 Author

**AAKASH P**

B.Tech Information Technology Student

Panimalar Engineering College

GitHub: [aakashp2008](https://github.com/aakashp2008)

**Project Repository:**  
[PyAnalytics – Expense Intelligence System](https://github.com/aakashp2008/PyAnalytics_Expense_Intelligence)

---

⭐ If you find this project useful, consider giving the repository a star.

**Built with Python, curiosity, and continuous learning.**