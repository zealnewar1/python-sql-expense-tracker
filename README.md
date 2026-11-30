# Personal Expense Tracker

A beginner-friendly command-line expense tracking application built using Python and SQLite. It helps users record, view, search, update, and delete their daily expenses while providing useful spending summaries.

## Application Screenshot

![Personal Expense Tracker](screenshots/expense-tracker-screenshot.png)

## Features

- Add new expenses with amount, category, description, and date.
- View all recorded expenses.
- Search expenses by category (case-insensitive).
- Update existing expense amounts.
- Delete expenses using their ID.
- Calculate total expenses.
- View category-wise expense summaries.
- Validate user inputs to prevent invalid entries.
- Store expense records in an SQLite database.

## Technologies Used

- Python
- SQLite
- SQL
- Git and GitHub

## Project Structure

```text
python-sql-expense-tracker/
│
├── main.py
├── database.py
├── expense.db
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zealnewar1/python-sql-expense-tracker.git
```

### 2. Navigate to the project directory

```bash
cd python-sql-expense-tracker
```

### 3. Run the application

```bash
python main.py
```

No external Python packages are currently required. SQLite and datetime are included with Python.

## How It Works

The application provides an interactive command-line menu. Users select an operation, enter the required information, and the application communicates with the SQLite database to perform the requested task.

- `main.py` handles the menu and user interaction.
- `database.py` contains database connection and SQL operations.
- SQLite stores expense records persistently.

## Future Improvements

- Monthly expense reports.
- User authentication.
- Budget tracking.
- Graphical user interface.
- Data export to CSV.

## Author

Rahul Pradhan