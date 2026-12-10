# Advanced Student Management System

A Python + MySQL console application created for Yuva Python Developer Internship Task 3 (Practical Implementation Project).

## Features
- Add, view, search, update and delete student records
- Mark daily attendance and view attendance percentage
- Store subject-wise marks and calculate average
- Record fee payments and view payment history
- Admin dashboard with student, attendance, marks and fee summaries
- Input validation, parameterized SQL queries, foreign keys and cascading deletion

## Technology
- Python 3
- MySQL Server / MySQL Workbench
- `mysql-connector-python`

## Folder structure
```text
Task3_Advanced_Student_Management_System/
├── src/
│   └── main.py
├── database/
│   └── schema.sql
├── requirements.txt
└── README.md
```

## Setup
1. Install Python 3 and MySQL Server.
2. Open `database/schema.sql` in MySQL Workbench and execute the script.
3. Install the dependency: `pip install -r requirements.txt`
4. Open `src/main.py` and replace `YOUR_MYSQL_PASSWORD` with your local MySQL root password.
5. Run: `python src/main.py`

## Important
This source package is prepared for review and local setup. Before describing it as tested, execute the SQL script and run each menu feature on your own computer. The current database settings are local-development defaults; do not publish real passwords.
