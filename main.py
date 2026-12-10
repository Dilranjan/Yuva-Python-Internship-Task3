import mysql.connector
from mysql.connector import Error
from datetime import datetime

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "student_management"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def read_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Enter a value of at least {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a value no greater than {maximum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def run_query(sql, values=None, fetch=False):
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, values or ())
        if fetch:
            return cursor.fetchall()
        connection.commit()
        return cursor.lastrowid
    except Error as error:
        print("Database error:", error)
        return None
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

def add_student():
    print("\n--- Add Student ---")
    sid = read_text("Student ID: ")
    name = read_text("Full name: ")
    email = read_text("Email: ")
    phone = read_text("Phone: ")
    course = read_text("Course: ")
    year = read_int("Study year (1-5): ", 1, 5)
    result = run_query(
        """INSERT INTO students
        (student_id, full_name, email, phone, course, study_year)
        VALUES (%s, %s, %s, %s, %s, %s)""",
        (sid, name, email, phone, course, year)
    )
    if result is not None:
        print("Student added successfully.")

def list_students():
    rows = run_query("SELECT * FROM students ORDER BY full_name", fetch=True)
    print("\n--- Student Directory ---")
    if not rows:
        print("No student records found.")
        return
    for row in rows:
        print(f"{row['student_id']} | {row['full_name']} | {row['course']} | Year {row['study_year']} | {row['email']}")

def search_student():
    sid = read_text("Enter Student ID: ")
    rows = run_query("SELECT * FROM students WHERE student_id = %s", (sid,), True)
    if rows:
        s = rows[0]
        print(f"\nID: {s['student_id']}\nName: {s['full_name']}\nEmail: {s['email']}\nPhone: {s['phone']}\nCourse: {s['course']}\nYear: {s['study_year']}")
    else:
        print("Student not found.")

def update_student():
    sid = read_text("Student ID to update: ")
    rows = run_query("SELECT * FROM students WHERE student_id = %s", (sid,), True)
    if not rows:
        print("Student not found.")
        return
    name = read_text("New full name: ")
    email = read_text("New email: ")
    phone = read_text("New phone: ")
    course = read_text("New course: ")
    year = read_int("New study year (1-5): ", 1, 5)
    run_query("""UPDATE students SET full_name=%s, email=%s, phone=%s,
                 course=%s, study_year=%s WHERE student_id=%s""",
              (name, email, phone, course, year, sid))
    print("Student details updated.")

def delete_student():
    sid = read_text("Student ID to delete: ")
    rows = run_query("SELECT student_id FROM students WHERE student_id=%s", (sid,), True)
    if not rows:
        print("Student not found.")
        return
    confirm = input("Delete this student and linked records? (y/n): ").strip().lower()
    if confirm == "y":
        run_query("DELETE FROM students WHERE student_id=%s", (sid,))
        print("Student deleted.")
    else:
        print("Deletion cancelled.")

def mark_attendance():
    print("\n--- Mark Attendance ---")
    sid = read_text("Student ID: ")
    exists = run_query("SELECT student_id FROM students WHERE student_id=%s", (sid,), True)
    if not exists:
        print("Student not found.")
        return
    date = read_text("Date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return
    status = read_text("Status (Present/Absent): ").capitalize()
    if status not in ("Present", "Absent"):
        print("Status must be Present or Absent.")
        return
    run_query("""INSERT INTO attendance (student_id, attendance_date, status)
                 VALUES (%s, %s, %s)
                 ON DUPLICATE KEY UPDATE status=VALUES(status)""", (sid, date, status))
    print("Attendance saved.")

def attendance_report():
    sid = read_text("Student ID: ")
    rows = run_query("""SELECT attendance_date, status FROM attendance
                        WHERE student_id=%s ORDER BY attendance_date DESC""", (sid,), True)
    if not rows:
        print("No attendance records found.")
        return
    present = sum(1 for row in rows if row["status"] == "Present")
    total = len(rows)
    print(f"\nAttendance for {sid}: {present}/{total} days ({present/total*100:.1f}%)")
    for row in rows:
        print(row["attendance_date"], "-", row["status"])

def add_marks():
    sid = read_text("Student ID: ")
    exists = run_query("SELECT student_id FROM students WHERE student_id=%s", (sid,), True)
    if not exists:
        print("Student not found.")
        return
    subject = read_text("Subject: ")
    exam = read_text("Exam/Assessment name: ")
    marks = read_int("Marks obtained (0-100): ", 0, 100)
    run_query("""INSERT INTO marks (student_id, subject, exam_name, marks_obtained)
                 VALUES (%s, %s, %s, %s)""", (sid, subject, exam, marks))
    print("Marks saved.")

def marks_report():
    sid = read_text("Student ID: ")
    rows = run_query("""SELECT subject, exam_name, marks_obtained FROM marks
                        WHERE student_id=%s ORDER BY subject""", (sid,), True)
    if not rows:
        print("No marks found.")
        return
    total = sum(row["marks_obtained"] for row in rows)
    print(f"\nMarks report for {sid}")
    for row in rows:
        print(f"{row['subject']} | {row['exam_name']} | {row['marks_obtained']}/100")
    print(f"Average: {total/len(rows):.2f}%")

def record_fee():
    sid = read_text("Student ID: ")
    exists = run_query("SELECT student_id FROM students WHERE student_id=%s", (sid,), True)
    if not exists:
        print("Student not found.")
        return
    amount = read_int("Fee amount (whole rupees): ", 1)
    date = read_text("Payment date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return
    method = read_text("Payment method: ")
    run_query("""INSERT INTO fee_payments (student_id, amount, payment_date, payment_method)
                 VALUES (%s, %s, %s, %s)""", (sid, amount, date, method))
    print("Fee payment recorded.")

def fee_report():
    sid = read_text("Student ID: ")
    rows = run_query("""SELECT amount, payment_date, payment_method FROM fee_payments
                        WHERE student_id=%s ORDER BY payment_date DESC""", (sid,), True)
    if not rows:
        print("No fee payments found.")
        return
    total = sum(row["amount"] for row in rows)
    print(f"\nFee report for {sid} | Total paid: Rs. {total}")
    for row in rows:
        print(f"Rs. {row['amount']} | {row['payment_date']} | {row['payment_method']}")

def dashboard():
    students = run_query("SELECT COUNT(*) AS total FROM students", fetch=True)
    attendance = run_query("SELECT COUNT(*) AS total FROM attendance", fetch=True)
    marks = run_query("SELECT COUNT(*) AS total FROM marks", fetch=True)
    fees = run_query("SELECT COALESCE(SUM(amount),0) AS total FROM fee_payments", fetch=True)
    print("\n========== ADMIN DASHBOARD ==========")
    print("Total students:", students[0]["total"] if students else 0)
    print("Attendance entries:", attendance[0]["total"] if attendance else 0)
    print("Marks entries:", marks[0]["total"] if marks else 0)
    print("Fees collected: Rs.", fees[0]["total"] if fees else 0)

def main():
    actions = {
        "1": add_student, "2": list_students, "3": search_student,
        "4": update_student, "5": delete_student, "6": mark_attendance,
        "7": attendance_report, "8": add_marks, "9": marks_report,
        "10": record_fee, "11": fee_report, "12": dashboard
    }
    while True:
        print("""
========================================
      STUDENT MANAGEMENT SYSTEM
========================================
1. Add student
2. View all students
3. Search student
4. Update student
5. Delete student
6. Mark attendance
7. Attendance report
8. Add marks
9. Marks report
10. Record fee payment
11. Fee report
12. Admin dashboard
0. Exit
""")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Thank you for using the system.")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Choose from 0 to 12.")

if __name__ == "__main__":
    main()
