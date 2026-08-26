import sqlite3

# ============================================================
# DATABASE CONNECTION
# ============================================================

try:
    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT,
            marks REAL
        )
    """)

    conn.commit()

    print("Database connected successfully.")

except sqlite3.Error as e:
    print("Database Error:", e)


# ============================================================
# 11. INSERT 10 STUDENTS USING executemany()
# ============================================================

def insert_10_students():

    try:

        students = [
            (1, "Anitha", 20, "Python", 85),
            (2, "Arun", 21, "Java", 78),
            (3, "Bhanu", 19, "Python", 92),
            (4, "Charan", 22, "Java", 65),
            (5, "Deepa", 20, "Python", 88),
            (6, "Eshwar", 21, "SQL", 72),
            (7, "Farah", 19, "SQL", 95),
            (8, "Gopi", 22, "Java", 58),
            (9, "Harsha", 20, "Python", 76),
            (10, "Akhil", 21, "SQL", 84)
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO students
            (id, name, age, course, marks)
            VALUES (?, ?, ?, ?, ?)
        """, students)

        conn.commit()

        print("\n10 students inserted successfully.")

    except sqlite3.Error as e:

        conn.rollback()

        print("Insert Error:", e)


# ============================================================
# DISPLAY ALL STUDENTS
# ============================================================

def display_students():

    try:

        cursor.execute("SELECT * FROM students")

        records = cursor.fetchall()

        print("\nID\tName\tAge\tCourse\tMarks")
        print("-" * 50)

        for student in records:

            print(
                student[0],
                "\t",
                student[1],
                "\t",
                student[2],
                "\t",
                student[3],
                "\t",
                student[4]
            )

    except sqlite3.Error as e:

        print("Display Error:", e)


# ============================================================
# 12. DISPLAY STUDENTS IN DESCENDING ORDER OF MARKS
# ============================================================

def descending_marks():

    try:

        cursor.execute("""
            SELECT * FROM students
            ORDER BY marks DESC
        """)

        records = cursor.fetchall()

        print("\nStudents in Descending Order of Marks")
        print("-" * 50)

        for student in records:

            print(
                student[0],
                student[1],
                student[3],
                student[4]
            )

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 13. DISPLAY TOP 3 STUDENTS
# ============================================================

def top_3_students():

    try:

        cursor.execute("""
            SELECT * FROM students
            ORDER BY marks DESC
            LIMIT 3
        """)

        records = cursor.fetchall()

        print("\nTop 3 Students")
        print("-" * 30)

        for student in records:

            print(
                "Name:", student[1],
                "| Marks:", student[4]
            )

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 14. TOTAL NUMBER OF STUDENTS USING COUNT()
# ============================================================

def total_students():

    try:

        cursor.execute("""
            SELECT COUNT(*) FROM students
        """)

        result = cursor.fetchone()

        print("\nTotal Number of Students:", result[0])

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 15. AVERAGE MARKS USING AVG()
# ============================================================

def average_marks():

    try:

        cursor.execute("""
            SELECT AVG(marks) FROM students
        """)

        result = cursor.fetchone()

        print("\nAverage Marks:", round(result[0], 2))

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 16. HIGHEST AND LOWEST MARKS
# ============================================================

def highest_lowest_marks():

    try:

        cursor.execute("""
            SELECT MAX(marks), MIN(marks)
            FROM students
        """)

        result = cursor.fetchone()

        print("\nHighest Marks:", result[0])
        print("Lowest Marks :", result[1])

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 17. COUNT STUDENTS COURSE-WISE USING GROUP BY
# ============================================================

def course_wise_count():

    try:

        cursor.execute("""
            SELECT course, COUNT(*)
            FROM students
            GROUP BY course
        """)

        records = cursor.fetchall()

        print("\nCourse-wise Student Count")
        print("-" * 35)

        for course, count in records:

            print(course, ":", count)

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 18. AVERAGE MARKS FOR EACH COURSE
# ============================================================

def course_wise_average():

    try:

        cursor.execute("""
            SELECT course, AVG(marks)
            FROM students
            GROUP BY course
        """)

        records = cursor.fetchall()

        print("\nCourse-wise Average Marks")
        print("-" * 35)

        for course, average in records:

            print(
                course,
                ":",
                round(average, 2)
            )

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 19. SEARCH STUDENTS WHOSE NAMES START WITH "A"
# ============================================================

def names_start_with_a():

    try:

        cursor.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
        """, ("A%",))

        records = cursor.fetchall()

        print("\nStudents Whose Names Start With A")
        print("-" * 40)

        for student in records:

            print(
                student[0],
                student[1],
                student[3],
                student[4]
            )

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 20. STUDENTS WHOSE MARKS ARE BETWEEN 60 AND 90
# ============================================================

def marks_between_60_90():

    try:

        cursor.execute("""
            SELECT * FROM students
            WHERE marks BETWEEN ? AND ?
        """, (60, 90))

        records = cursor.fetchall()

        print("\nStudents With Marks Between 60 and 90")
        print("-" * 45)

        for student in records:

            print(
                student[0],
                student[1],
                student[3],
                student[4]
            )

    except sqlite3.Error as e:

        print("Error:", e)


# ============================================================
# 21. CRUD - ADD STUDENT
# ============================================================

def add_student():

    try:

        student_id = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        cursor.execute("""
            INSERT INTO students
            (id, name, age, course, marks)
            VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            name,
            age,
            course,
            marks
        ))

        conn.commit()

        print("\nStudent added successfully.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter valid numeric values.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nInsert Error:", e)


# ============================================================
# 21. CRUD - SEARCH STUDENT
# ============================================================

def search_student():

    try:

        student_id = int(input("Enter Student ID: "))

        cursor.execute("""
            SELECT * FROM students
            WHERE id = ?
        """, (student_id,))

        student = cursor.fetchone()

        if student:

            print("\nStudent Details")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Marks:", student[4])

        else:

            print("\nStudent not found.")

    except ValueError:

        print("\nPlease enter a valid ID.")

    except sqlite3.Error as e:

        print("Search Error:", e)


# ============================================================
# 21. CRUD - UPDATE STUDENT
# ============================================================

def update_student():

    try:

        student_id = int(input("Enter Student ID to update: "))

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

        if cursor.rowcount == 0:

            print("\nStudent not found.")

            conn.rollback()

        else:

            conn.commit()

            print("\nStudent updated successfully.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter valid values.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nUpdate Error:", e)


# ============================================================
# 21. CRUD - DELETE STUDENT
# ============================================================

def delete_student():

    try:

        student_id = int(input("Enter Student ID to delete: "))

        cursor.execute("""
            DELETE FROM students
            WHERE id = ?
        """, (student_id,))

        if cursor.rowcount == 0:

            print("\nStudent not found.")

            conn.rollback()

        else:

            conn.commit()

            print("\nStudent deleted successfully.")

    except ValueError:

        conn.rollback()

        print("\nPlease enter a valid ID.")

    except sqlite3.Error as e:

        conn.rollback()

        print("\nDelete Error:", e)


# ============================================================
# 22, 23, 24. MENU-DRIVEN CRUD APPLICATION
# ============================================================

def menu():

    while True:

        print("\n======================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Display All Students")
        print("2. Add Student")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")

        print("\n--- SQL Operations ---")

        print("6. Descending Order of Marks")
        print("7. Top 3 Students")
        print("8. Total Number of Students")
        print("9. Average Marks")
        print("10. Highest and Lowest Marks")
        print("11. Course-wise Student Count")
        print("12. Course-wise Average Marks")
        print("13. Names Starting With A")
        print("14. Marks Between 60 and 90")

        print("\n15. Exit")

        choice = input("\nEnter your choice: ")


        if choice == "1":

            display_students()

        elif choice == "2":

            add_student()

        elif choice == "3":

            search_student()

        elif choice == "4":

            update_student()

        elif choice == "5":

            delete_student()

        elif choice == "6":

            descending_marks()

        elif choice == "7":

            top_3_students()

        elif choice == "8":

            total_students()

        elif choice == "9":

            average_marks()

        elif choice == "10":

            highest_lowest_marks()

        elif choice == "11":

            course_wise_count()

        elif choice == "12":

            course_wise_average()

        elif choice == "13":

            names_start_with_a()

        elif choice == "14":

            marks_between_60_90()

        elif choice == "15":

            print("\nProgram closed.")

            break

        else:

            print("\nInvalid choice. Please try again.")


# ============================================================
# MAIN PROGRAM
# ============================================================

insert_10_students()

menu()


# ============================================================
# CLOSE DATABASE
# ============================================================

conn.close()

print("\nDatabase connection closed.")