# Task 4 Test Plan and Results Template

## Scope
Test the Task 3 Advanced Student Management System. Automated unit tests focus on input validation and selected module behavior. The database helper is mocked, so these tests do not verify a live MySQL connection.

## Test cases

| ID | Module | Input / scenario | Expected result |
|---|---|---|---|
| TC-01 | Input validation | Enter text where integer is expected | Prompt repeats until integer is entered |
| TC-02 | Input validation | Enter blank text | Prompt repeats until non-empty text is entered |
| TC-03 | Student | Add a valid student | Parameterized INSERT uses the supplied values |
| TC-04 | Student | Search an unknown student ID | Not-found path is displayed without a crash |
| TC-05 | Attendance | Valid date and 'present' | Attendance is saved with status 'Present' |
| TC-06 | Attendance | Invalid date format | No attendance INSERT is issued |
| TC-07 | Marks | Enter 101 marks | Value is rejected and input is requested again |
| TC-08 | Fees | Enter an unknown student ID | Fee insertion is stopped |

## Run automated tests
From the Task 3 repository root, where `src/main.py` exists:
`python -m unittest discover -s tests -v`

## Manual integration and system checks (pending until actually run)
1. Execute `database/schema.sql` in MySQL Workbench.
2. Configure the local MySQL password in `src/main.py`.
3. Add, list, search, update, and delete a test student.
4. Record attendance and check the percentage report.
5. Add marks and check the calculated average.
6. Record fee payments and check the total.
7. Confirm linked records are deleted when a student is deleted.
8. Try duplicate IDs/emails, invalid dates, missing student IDs, and invalid menu choices.

## Result recording
For each test, record: Pass / Fail / Not Run, actual output, date, and any defect. Do not mark a test Passed until it has been executed and its result observed.

## Limitation
The automated tests use mocked database calls. They are unit tests, not live MySQL integration tests. Full system testing and user acceptance testing require running the project with a configured MySQL server.
