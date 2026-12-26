# 🌌 PRISM GALAXY — FULL FUSION EDITION

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
  <img src="https://img.shields.io/badge/Flask-Web%20Dashboard-black?logo=flask">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite">
  <img src="https://img.shields.io/badge/Testing-Pytest-green?logo=pytest">
  <img src="https://img.shields.io/badge/Analytics-Data%20Visualization-orange">
  <img src="https://img.shields.io/badge/Reports-PDF%20%7C%20Charts-purple">
  <img src="https://img.shields.io/badge/Status-Completed-success">
</p>

<p align="center">
  <b>A Python-powered expense intelligence and financial tracking system that combines a Flask web dashboard, SQLite database, command-line interface, CSV processing, financial analytics, interactive visualizations, and PDF reporting in one unified application.</b>
</p>

---

## 📌 Overview

**PRISM GALAXY — FULL FUSION EDITION** is a Python-based expense management and analytics application designed to simplify personal expense tracking and transform transaction records into meaningful financial insights.

The application combines a command-line interface with a web-based dashboard, allowing users to manage expenses, analyze spending patterns, import CSV records, and generate reports.

The system provides:

- Expense tracking and management
- Total spending overview
- Category-wise spending analytics
- Monthly expense filtering
- CSV data import and validation
- Interactive financial visualizations
- PDF and JSON reports
- Automated testing
- SQLite-based persistent storage

The project demonstrates how Python, database management, web development, data processing, and software testing can work together to build a practical financial application.

---

## 🎯 Objectives

- Build a complete expense tracking application using Python.
- Store financial records using SQLite.
- Provide both CLI and web-based interfaces.
- Import and validate expense records from CSV files.
- Analyze spending by category and month.
- Display financial information through a dashboard.
- Generate charts and downloadable reports.
- Implement input validation and error handling.
- Verify application functionality through automated tests.
- Organize the application using modular programming principles.

---

## 🚀 Key Features

### 🌌 1. Financial Dashboard

The Flask dashboard provides an overview of financial activity.

Features include:

- Total expenditure overview
- Expense statistics
- Category-wise spending breakdown
- Interactive spending chart
- Recent transaction details
- Financial summary cards
- Organized dashboard layout

---

### 💳 2. Expense Manager

Manage financial transactions through the web interface.

Features include:

- Add new expense records
- View existing transactions
- Delete individual expenses
- Filter expenses by month
- Validate expense amounts
- Display input validation errors
- Store records persistently in SQLite

---

### 📂 3. CSV Import and Processing

Import expense records from CSV files.

The application supports:

- Required-column validation
- Date validation
- Amount validation
- Invalid-row handling
- Duplicate detection
- Import summaries
- Database insertion

Expected CSV columns:

```text
date,category,description,amount
```

---

### 📊 4. Financial Analytics

Analyze expense information using Python and SQL.

Features include:

- Total spending calculations
- Category-wise expense aggregation
- Monthly summaries
- Spending distribution
- Financial data analysis

---

### 📈 5. Data Visualization

Generate graphical representations of financial data.

Visualization features include:

- Category spending charts
- Spending distribution charts
- Matplotlib-based visualizations
- Interactive dashboard charts

---

### 📄 6. PDF and JSON Reports

Generate structured financial reports.

Supported outputs include:

- PDF financial reports using ReportLab
- Category-wise JSON exports
- Generated chart images
- Organized reporting outputs

---

### ⚙️ 7. Command-Line Interface

The CLI provides direct access to expense management operations.

Supported operations include:

- Import expenses
- Add transactions
- List expenses
- Search records
- Delete transactions
- Generate summaries
- Export records
- Generate charts
- Generate PDF reports

---

### 🛡️ 8. Validation and Error Handling

The application validates important user inputs.

Validation includes:

- Positive expense amounts
- Finite numeric values
- Valid CSV columns
- Valid transaction dates
- Duplicate record protection
- Friendly error messages
- Safe database operations

---

## 🧠 Application Architecture

The application follows a modular architecture that separates database operations, business logic, analytics, reporting, and presentation.

```text
                 USER
                   │
          ┌────────┴────────┐
          │                 │
          ▼                 ▼
      WEB DASHBOARD       CLI
          │                 │
          └────────┬────────┘
                   │
                   ▼
            APPLICATION LOGIC
                   │
        ┌──────────┼──────────┐
        │          │          │
        ▼          ▼          ▼
    EXPENSES    ANALYTICS   CSV PROCESSING
        │          │          │
        └──────────┼──────────┘
                   │
                   ▼
              SQLITE DATABASE
                   │
          ┌────────┼────────┐
          │        │        │
          ▼        ▼        ▼
        CHARTS    JSON      PDF
```

---

## 📂 Project Structure

```text
PyAnalytics_Expense_Intelligence/
│
├── app.py                  # Flask web application
├── main.py                 # Command-line interface
├── db.py                   # SQLite database operations
├── tracker.py              # Expense tracking logic
├── analytics.py            # Financial analytics
├── visuals.py              # Chart generation
├── pdf_report.py           # PDF report generation
│
├── templates/
│   ├── base.html            # Main application layout
│   ├── index.html           # Financial dashboard
│   └── expenses.html        # Expense Manager
│
├── tests/
│   └── test_db.py           # Automated tests
│
├── data/
│   └── expenses.csv         # Sample CSV data
│
├── reports/                 # Generated reports
├── requirements.txt         # Project dependencies
├── README.md                # Documentation
└── .gitignore
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| JavaScript | Interactive functionality |
| Jinja2 | Dynamic HTML templates |
| Chart.js | Dashboard visualizations |
| Matplotlib | Data visualization |
| ReportLab | PDF report generation |
| Pytest | Automated testing |
| Git & GitHub | Version control |

---

## 💻 Requirements

- Python 3.10 or higher
- pip package manager
- Modern web browser
- Git (for cloning the repository)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aakashp2008/PyAnalytics_Expense_Intelligence.git
```

### 2. Open the Project

```bash
cd PyAnalytics_Expense_Intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## ▶️ Usage

### 🌐 Run the Web Application

Start the Flask application:

```bash
flask --app app run
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

### Available Web Pages

| Route | Function |
|---|---|
| `/` | Financial Dashboard |
| `/expenses` | Expense Manager |

---

### 💻 Run the CLI

Display available commands:

```bash
python main.py --help
```

Import expense data:

```bash
python main.py import data/expenses.csv
```

View all-time spending:

```bash
python main.py summary
```

View monthly spending:

```bash
python main.py summary --month 2026-11
```

Add a new expense:

```bash
python main.py add --date 2026-11-12 --category Food --description "Lunch" --amount 120
```

List expenses:

```bash
python main.py list
```

Search expenses:

```bash
python main.py search lunch
```

Generate charts:

```bash
python main.py charts
```

Generate a PDF report:

```bash
python main.py report
```

---

## 📝 Example Workflow

### Step 1 — Import Expense Data

Import records from a CSV file using the CLI.

### Step 2 — Open the Dashboard

Launch the Flask application and view the financial dashboard.

### Step 3 — Analyze Spending

Explore total expenditure, category-wise analytics, and recent transactions.

### Step 4 — Manage Expenses

Open the Expense Manager to add, view, filter, or delete transactions.

### Step 5 — Generate Reports

Use the CLI to generate charts and PDF reports.

---

## 🧪 Automated Testing

The project includes automated tests using Pytest.

Run the complete test suite:

```bash
python -m pytest -v
```

The tests cover:

- Database initialization
- Expense insertion
- Expense retrieval
- CSV import
- Duplicate detection
- Expense deletion
- Data export
- CLI operations
- Flask dashboard routes
- Expense Manager functionality
- Input validation

Tests use temporary databases and test data to avoid modifying personal expense records.

---

## 🔐 Database Management

The application uses SQLite for persistent expense storage.

Database functionality includes:

- Automatic database schema creation
- Expense insertion and retrieval
- Category-based aggregation
- Monthly filtering
- Parameterized SQL queries
- Duplicate protection
- CSV import and export

The application uses parameterized SQL values to help protect database operations against SQL injection.

---

## 📊 Generated Outputs

The project supports the generation of:

```text
reports/
│
├── category_spending.png
├── spending_distribution.png
└── PyAnalytics_Monthly_Report.pdf
```

Additional JSON category reports can also be generated through the reporting functionality.

---

## 🎬 Project Demonstration

The project demonstration showcases the complete expense management workflow.

1. Import expense records through the CLI.
2. Launch the Flask web application.
3. Explore the PRISM GALAXY dashboard.
4. Add a new expense using the Expense Manager.
5. View the updated transaction list.
6. Demonstrate expense validation.
7. Run the automated test suite.

---

## 🔄 Future Enhancements

Potential future improvements include:

- Advanced spending insights
- Budget planning and tracking
- Custom date-range analytics
- Additional export formats
- Recurring expense management
- Enhanced report customization
- Improved data visualization
- Deployment to a cloud hosting platform
- Additional automated test coverage

---

## 🎓 Real-World Application

PRISM GALAXY demonstrates how an expense tracking system can help individuals organize financial records and understand spending patterns.

A production version could be extended with budgeting tools, recurring transaction management, secure user accounts, and additional financial analytics.

---

## 📌 Important Note

This project is intended for educational, portfolio, and learning purposes.

Expense records are stored locally using SQLite. Users should maintain appropriate backups of their personal database and avoid sharing sensitive financial information.

---

## 📌 Resume Project Description

**PRISM GALAXY — Expense Intelligence System** — Developed a modular Python expense management application integrating Flask, SQLite, CSV processing, financial analytics, interactive dashboards, PDF reporting, and automated Pytest testing. Implemented expense validation, category-wise spending analysis, monthly filtering, and both CLI and web-based interfaces.

---

## 💡 Skills Demonstrated

- Python Programming
- Object-Oriented Programming
- Flask Web Development
- SQLite Database Management
- SQL and Parameterized Queries
- CSV Processing
- Data Validation
- Exception Handling
- Financial Analytics
- Data Visualization
- HTML and CSS
- JavaScript
- Jinja Templates
- PDF Report Generation
- Automated Testing
- Software Architecture
- Git and GitHub

---

## 👨‍💻 Author

**AAKASH P**

B.Tech Information Technology Student

Panimalar Engineering College

---

## 🔗 GitHub

**GitHub:** [aakashp2008](https://github.com/aakashp2008)

**Project Repository:**

[PyAnalytics_Expense_Intelligence](https://github.com/aakashp2008/PyAnalytics_Expense_Intelligence)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

---

## 📄 License

This project is intended for educational, portfolio, and learning purposes.
