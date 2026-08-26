import sqlite3


# ============================================================
# DATABASE CONNECTION
# ============================================================

try:
    conn = sqlite3.connect("student_management.db")
    cursor = conn.cursor()

    # Create students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL,
            marks REAL NOT NULL
        )
    """)

    conn.commit()

    print("Database connected successfully.")

except sqlite3.Error as e:
    print("Database Error:", e)


# ============================================================
# 1. ADD STUDENT
# ============================================================

def add_student():

    try:

        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        cursor.execute("""
            INSERT INTO students
            (name, age, course, marks)
            VALUES (?, ?, ?, ?)
        """, (name, age, course, marks))

        conn.commit()

        print("\nStudent added successfully.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter valid age and marks.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nError:", e)


# ============================================================
# 2. VIEW ALL STUDENTS
# ============================================================

def view_students():

    try:

        cursor.execute("""
            SELECT *
            FROM students
            ORDER BY id
        """)

        students = cursor.fetchall()

        if len(students) == 0:

            print("\nNo students found.")

            return

        print("\n")
        print("=" * 70)
        print("                 ALL STUDENTS")
        print("=" * 70)

        print(
            f"{'ID':<5}"
            f"{'Name':<20}"
            f"{'Age':<8}"
            f"{'Course':<20}"
            f"{'Marks':<10}"
        )

        print("-" * 70)

        for student in students:

            print(
                f"{student[0]:<5}"
                f"{student[1]:<20}"
                f"{student[2]:<8}"
                f"{student[3]:<20}"
                f"{student[4]:<10}"
            )

    except sqlite3.Error as e:

        print("\nError:", e)


# ============================================================
# 3. SEARCH STUDENT
# ============================================================

def search_student():

    try:

        print("\nSearch Student")
        print("1. Search by ID")
        print("2. Search by Name")

        choice = input("Enter choice: ")

        if choice == "1":

            student_id = int(
                input("Enter Student ID: ")
            )

            cursor.execute("""
                SELECT *
                FROM students
                WHERE id = ?
            """, (student_id,))

        elif choice == "2":

            name = input(
                "Enter Student Name: "
            )

            cursor.execute("""
                SELECT *
                FROM students
                WHERE name LIKE ?
            """, ("%" + name + "%",))

        else:

            print("Invalid choice.")

            return

        students = cursor.fetchall()

        if len(students) == 0:

            print("\nStudent not found.")

            return

        print("\nSearch Results")
        print("-" * 70)

        for student in students:

            print(
                "ID:", student[0],
                "| Name:", student[1],
                "| Age:", student[2],
                "| Course:", student[3],
                "| Marks:", student[4]
            )

    except ValueError:

        print("\nPlease enter a valid ID.")

    except sqlite3.Error as e:

        print("\nSearch Error:", e)


# ============================================================
# 4. UPDATE STUDENT
# ============================================================

def update_student():

    try:

        student_id = int(
            input("Enter Student ID to update: ")
        )

        # Check student exists
        cursor.execute("""
            SELECT *
            FROM students
            WHERE id = ?
        """, (student_id,))

        student = cursor.fetchone()

        if student is None:

            print("\nStudent not found.")

            return

        print("\nEnter new details.")

        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        course = input("Enter New Course: ")
        marks = float(input("Enter New Marks: "))

        cursor.execute("""
            UPDATE students
            SET name = ?,
                age = ?,
                course = ?,
                marks = ?
            WHERE id = ?
        """, (
            name,
            age,
            course,
            marks,
            student_id
        ))

        conn.commit()

        print("\nStudent updated successfully.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter valid values.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nUpdate Error:", e)


# ============================================================
# 5. DELETE STUDENT
# ============================================================

def delete_student():

    try:

        student_id = int(
            input("Enter Student ID to delete: ")
        )

        # Check student exists
        cursor.execute("""
            SELECT *
            FROM students
            WHERE id = ?
        """, (student_id,))

        student = cursor.fetchone()

        if student is None:

            print("\nStudent not found.")

            return

        print(
            "\nStudent:",
            student[1],
            "| Marks:",
            student[4]
        )

        confirm = input(
            "Are you sure you want to delete? (yes/no): "
        )

        if confirm.lower() == "yes":

            cursor.execute("""
                DELETE FROM students
                WHERE id = ?
            """, (student_id,))

            conn.commit()

            print("\nStudent deleted successfully.")

        else:

            print("\nDelete cancelled.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter a valid ID.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nDelete Error:", e)


# ============================================================
# 6. SHOW TOP STUDENTS
# ============================================================

def top_students():

    try:

        number = int(
            input("How many top students? ")
        )

        cursor.execute("""
            SELECT *
            FROM students
            ORDER BY marks DESC
            LIMIT ?
        """, (number,))

        students = cursor.fetchall()

        if len(students) == 0:

            print("\nNo students found.")

            return

        print("\nTop Students")
        print("=" * 60)

        print(
            f"{'Rank':<8}"
            f"{'Name':<20}"
            f"{'Course':<20}"
            f"{'Marks':<10}"
        )

        print("-" * 60)

        rank = 1

        for student in students:

            print(
                f"{rank:<8}"
                f"{student[1]:<20}"
                f"{student[3]:<20}"
                f"{student[4]:<10}"
            )

            rank += 1

    except ValueError:

        print("\nPlease enter a valid number.")

    except sqlite3.Error as e:

        print("\nError:", e)


# ============================================================
# 7. COURSE-WISE STATISTICS
# ============================================================

def course_statistics():

    try:

        cursor.execute("""
            SELECT
                course,
                COUNT(*) AS student_count,
                AVG(marks) AS average_marks,
                MAX(marks) AS highest_marks,
                MIN(marks) AS lowest_marks

            FROM students

            GROUP BY course

            ORDER BY course
        """)

        records = cursor.fetchall()

        if len(records) == 0:

            print("\nNo student data available.")

            return

        print("\nCourse-wise Statistics")
        print("=" * 80)

        print(
            f"{'Course':<20}"
            f"{'Students':<10}"
            f"{'Average':<12}"
            f"{'Highest':<12}"
            f"{'Lowest':<12}"
        )

        print("-" * 80)

        for record in records:

            print(
                f"{record[0]:<20}"
                f"{record[1]:<10}"
                f"{record[2]:<12.2f}"
                f"{record[3]:<12.2f}"
                f"{record[4]:<12.2f}"
            )

    except sqlite3.Error as e:

        print("\nStatistics Error:", e)


# ============================================================
# 8. AVERAGE MARKS
# ============================================================

def average_marks():

    try:

        cursor.execute("""
            SELECT AVG(marks)
            FROM students
        """)

        result = cursor.fetchone()

        if result[0] is None:

            print("\nNo marks available.")

        else:

            print(
                "\nAverage Marks:",
                round(result[0], 2)
            )

    except sqlite3.Error as e:

        print("\nError:", e)


# ============================================================
# 9. STUDENT COUNT
# ============================================================

def student_count():

    try:

        cursor.execute("""
            SELECT COUNT(*)
            FROM students
        """)

        result = cursor.fetchone()

        print(
            "\nTotal Number of Students:",
            result[0]
        )

    except sqlite3.Error as e:

        print("\nError:", e)


# ============================================================
# 10. MENU-DRIVEN INTERFACE
# ============================================================

def menu():

    while True:

        print("\n")
        print("=" * 50)
        print("       STUDENT MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Top Students")
        print("7. Course-wise Statistics")
        print("8. Average Marks")
        print("9. Student Count")
        print("10. Exit")

        print("=" * 50)

        choice = input(
            "Enter your choice: "
        )


        if choice == "1":

            add_student()


        elif choice == "2":

            view_students()


        elif choice == "3":

            search_student()


        elif choice == "4":

            update_student()


        elif choice == "5":

            delete_student()


        elif choice == "6":

            top_students()


        elif choice == "7":

            course_statistics()


        elif choice == "8":

            average_marks()


        elif choice == "9":

            student_count()


        elif choice == "10":

            print(
                "\nThank you for using "
                "Student Management System."
            )

            break


        else:

            print(
                "\nInvalid choice. "
                "Please select 1-10."
            )


# ============================================================
# RUN PROGRAM
# ============================================================

try:

    menu()

except KeyboardInterrupt:

    print("\n\nProgram interrupted.")

except Exception as e:

    print("\nUnexpected Error:", e)


# ============================================================
# CLOSE DATABASE
# ============================================================

finally:

    conn.close()

    print("Database connection closed.")