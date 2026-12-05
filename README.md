# Personal Expense Tracker

A web-based Personal Expense Tracker developed using **Python, Flask, and SQLite**. This application helps users record daily expenses, organize spending by categories, and monitor their total expenses through a simple dashboard.

## Features

- **Add Expenses:** Record expenses with title, category, amount, and date.
- **View Expenses:** Display all recorded transactions.
- **Delete Expenses:** Remove unwanted expense records.
- **Category Filtering:** Filter expenses based on categories.
- **Total Calculation:** Automatically calculate total expenses.
- **Category-wise Summary:** Calculate spending for individual categories.
- **Data Storage:** Store expense records permanently using SQLite.
- **Input Validation:** Validate expense details before saving.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2

## Project Structure

```text
expense_tracker/
│
├── app.py
├── database.db
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── add_expense.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd expense_tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000/
```

The SQLite database and expense table are automatically created when the application starts.

## Expense Categories

The application supports the following categories:

- Food
- Travel
- Shopping
- Education
- Entertainment
- Other

## Database Structure

The application uses SQLite with the following fields:

| Field | Description |
|---|---|
| id | Unique expense ID |
| title | Expense description |
| category | Expense category |
| amount | Expense amount |
| expense_date | Date of expense |

## SQL Concepts Used

- `SUM()` – Calculate total expenses.
- `GROUP BY` – Generate category-wise expense summaries.
- `WHERE` – Filter expenses by category.
- `ORDER BY` – Sort expenses by date.
- `INSERT` – Add new expense records.
- `DELETE` – Remove expense records.

## Learning Outcomes

- Building web applications using Flask.
- Integrating Python with SQLite databases.
- Implementing database CRUD operations.
- Working with SQL aggregate functions.
- Handling form submissions and user input validation.
- Understanding backend business logic and dynamic web pages.

## Screenshots
