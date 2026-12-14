# Advanced Student Management System

A Python and MySQL console application prepared for the Yuva Python
Developer Internship.

## Project Overview

The project is designed to manage student records and related academic
information through a Python application connected to a MySQL database.

## Features

-   Add, view, search, update and delete student records
-   Record daily attendance and view attendance percentage
-   Store subject-wise marks and calculate averages
-   Record fee payments and view payment history
-   View student, attendance, marks and fee summaries
-   Validate user input and use SQL queries for database operations

## Technology

-   Python 3
-   MySQL Server / MySQL Workbench
-   `mysql-connector-python`

## Repository Structure

``` text
Yuva-Python-Internship-Task3/
├── database/
│   └── schema.sql
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── .dockerignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── DEPLOYMENT_GUIDE.md
├── MONITORING_AND_BACKUP.md
├── PRODUCTION_CHECKLIST.md
├── README.md
├── README_TASK4.md
├── TEST_PLAN_AND_RESULTS.md
└── requirements.txt
```

## Basic Setup

1.  Install Python 3 and MySQL Server.

2.  Create the project database and tables by running
    `database/schema.sql` in MySQL Workbench.

3.  Install the Python dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

4.  Review the database connection settings in `src/main.py` and
    configure them for your local MySQL setup.

5.  Run the application:

    ``` bash
    python src/main.py
    ```

> The exact database settings may need to be adjusted for the local
> MySQL username, password and database configuration.

## Task 4 -- Testing and Quality Assurance

The `tests/` folder contains the prepared test module.
`TEST_PLAN_AND_RESULTS.md` describes the planned test coverage and
current testing status. The test suite and database integration still
need to be executed and verified in a suitable Python/MySQL environment.
Do not treat the tests as passed until they have actually been run.

## Task 5 -- Deployment and Production

The repository includes deployment preparation files and documentation:

-   `Dockerfile` and `docker-compose.yml`
-   `.dockerignore` and `.env.example`
-   `DEPLOYMENT_GUIDE.md`
-   `MONITORING_AND_BACKUP.md`
-   `PRODUCTION_CHECKLIST.md`

These files provide a deployment template and operational guidance.
Docker execution, production database configuration, staging checks and
public deployment have not yet been verified. Review the guide and
validate the configuration before using it in a real environment.

## Security Notes

-   Use your own strong database passwords in a local `.env` file when
    required by the deployment setup.
-   Never commit a real `.env` file, database password, API key or other
    secret to GitHub.
-   The committed `.env.example` is only a sample configuration
    template. Replace its placeholder values locally; do not use
    placeholder passwords in production.

## Internship Tasks

This repository contains the practical implementation project (Task 3),
its testing and quality assurance materials (Task 4), and
deployment/production preparation materials (Task 5).
