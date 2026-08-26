import sqlite3
import time


# ============================================================
# 25, 26. CREATE DATABASE AND THREE TABLES
# ============================================================

class Database:

    def __init__(self, db_name="college_advanced.db"):

        self.conn = sqlite3.connect(db_name)

        # Enable Foreign Key support in SQLite
        self.conn.execute("PRAGMA foreign_keys = ON")

        self.cursor = self.conn.cursor()

        self.create_tables()


    # ========================================================
    # CREATE TABLES
    # ========================================================

    def create_tables(self):

        try:

            # STUDENTS TABLE
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    email TEXT UNIQUE
                )
            """)


            # COURSES TABLE
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS courses (
                    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    course_name TEXT NOT NULL UNIQUE,
                    duration INTEGER
                )
            """)


            # ENROLLMENTS TABLE
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS enrollments (
                    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,

                    student_id INTEGER NOT NULL,
                    course_id INTEGER NOT NULL,

                    enrollment_date TEXT,

                    FOREIGN KEY (student_id)
                        REFERENCES students(student_id)
                        ON DELETE CASCADE,

                    FOREIGN KEY (course_id)
                        REFERENCES courses(course_id)
                        ON DELETE CASCADE,

                    UNIQUE(student_id, course_id)
                )
            """)

            self.conn.commit()

            print("Tables created successfully.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Table creation error:", e)


    # ========================================================
    # 30. CREATE / INSERT STUDENT
    # ========================================================

    def add_student(self, name, age, email):

        try:

            self.cursor.execute("""
                INSERT INTO students
                (name, age, email)
                VALUES (?, ?, ?)
            """, (name, age, email))

            self.conn.commit()

            print("Student added successfully.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Student insert error:", e)


    # ========================================================
    # 30. CREATE / INSERT COURSE
    # ========================================================

    def add_course(self, course_name, duration):

        try:

            self.cursor.execute("""
                INSERT INTO courses
                (course_name, duration)
                VALUES (?, ?)
            """, (course_name, duration))

            self.conn.commit()

            print("Course added successfully.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Course insert error:", e)


    # ========================================================
    # INSERT ENROLLMENT
    # ========================================================

    def enroll_student(self, student_id, course_id, date):

        try:

            self.cursor.execute("""
                INSERT INTO enrollments
                (student_id, course_id, enrollment_date)
                VALUES (?, ?, ?)
            """, (student_id, course_id, date))

            self.conn.commit()

            print("Student enrolled successfully.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Enrollment error:", e)


    # ========================================================
    # 30. READ - DISPLAY STUDENTS
    # ========================================================

    def display_students(self):

        try:

            self.cursor.execute("""
                SELECT *
                FROM students
            """)

            records = self.cursor.fetchall()

            print("\nStudents")
            print("-" * 50)

            for student in records:

                print(
                    student[0],
                    student[1],
                    student[2],
                    student[3]
                )

        except sqlite3.Error as e:

            print("Display error:", e)


    # ========================================================
    # DISPLAY COURSES
    # ========================================================

    def display_courses(self):

        try:

            self.cursor.execute("""
                SELECT *
                FROM courses
            """)

            records = self.cursor.fetchall()

            print("\nCourses")
            print("-" * 50)

            for course in records:

                print(
                    course[0],
                    course[1],
                    course[2],
                    "months"
                )

        except sqlite3.Error as e:

            print("Display error:", e)


    # ========================================================
    # 27. JOIN
    # DISPLAY STUDENT NAMES WITH COURSE NAMES
    # ========================================================

    def student_course_join(self):

        try:

            self.cursor.execute("""
                SELECT
                    students.name,
                    courses.course_name

                FROM students

                INNER JOIN enrollments
                    ON students.student_id =
                       enrollments.student_id

                INNER JOIN courses
                    ON enrollments.course_id =
                       courses.course_id
            """)

            records = self.cursor.fetchall()

            print("\nStudent Name - Course Name")
            print("-" * 50)

            for name, course in records:

                print(
                    "Student:",
                    name,
                    "| Course:",
                    course
                )

        except sqlite3.Error as e:

            print("JOIN error:", e)


    # ========================================================
    # 28. STUDENTS NOT ENROLLED IN ANY COURSE
    # ========================================================

    def students_without_course(self):

        try:

            self.cursor.execute("""
                SELECT
                    students.student_id,
                    students.name

                FROM students

                LEFT JOIN enrollments
                    ON students.student_id =
                       enrollments.student_id

                WHERE enrollments.student_id IS NULL
            """)

            records = self.cursor.fetchall()

            print("\nStudents Not Enrolled")
            print("-" * 40)

            for student_id, name in records:

                print(
                    "ID:",
                    student_id,
                    "| Name:",
                    name
                )

        except sqlite3.Error as e:

            print("Error:", e)


    # ========================================================
    # 29. NUMBER OF STUDENTS IN EACH COURSE
    # ========================================================

    def students_per_course(self):

        try:

            self.cursor.execute("""
                SELECT
                    courses.course_name,
                    COUNT(enrollments.student_id)

                FROM courses

                LEFT JOIN enrollments
                    ON courses.course_id =
                       enrollments.course_id

                GROUP BY
                    courses.course_id,
                    courses.course_name
            """)

            records = self.cursor.fetchall()

            print("\nStudents in Each Course")
            print("-" * 50)

            for course, count in records:

                print(
                    "Course:",
                    course,
                    "| Students:",
                    count
                )

        except sqlite3.Error as e:

            print("Error:", e)


    # ========================================================
    # 30. UPDATE STUDENT
    # ========================================================

    def update_student(
        self,
        student_id,
        name,
        age,
        email
    ):

        try:

            self.cursor.execute("""
                UPDATE students

                SET name = ?,
                    age = ?,
                    email = ?

                WHERE student_id = ?
            """, (
                name,
                age,
                email,
                student_id
            ))

            self.conn.commit()

            if self.cursor.rowcount > 0:

                print("Student updated successfully.")

            else:

                print("Student not found.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Update error:", e)


    # ========================================================
    # 30. DELETE STUDENT
    # ========================================================

    def delete_student(self, student_id):

        try:

            self.cursor.execute("""
                DELETE FROM students
                WHERE student_id = ?
            """, (student_id,))

            self.conn.commit()

            if self.cursor.rowcount > 0:

                print("Student deleted successfully.")

            else:

                print("Student not found.")

        except sqlite3.Error as e:

            self.conn.rollback()

            print("Delete error:", e)


    # ========================================================
    # 31. STUDENT SEARCH WITH MULTIPLE FILTERS
    # ========================================================

    def search_students(
        self,
        name=None,
        min_age=None,
        max_age=None,
        email=None
    ):

        try:

            query = """
                SELECT *
                FROM students
                WHERE 1=1
            """

            parameters = []


            # NAME FILTER
            if name:

                query += """
                    AND name LIKE ?
                """

                parameters.append("%" + name + "%")


            # MINIMUM AGE FILTER
            if min_age is not None:

                query += """
                    AND age >= ?
                """

                parameters.append(min_age)


            # MAXIMUM AGE FILTER
            if max_age is not None:

                query += """
                    AND age <= ?
                """

                parameters.append(max_age)


            # EMAIL FILTER
            if email:

                query += """
                    AND email LIKE ?
                """

                parameters.append("%" + email + "%")


            self.cursor.execute(
                query,
                parameters
            )

            records = self.cursor.fetchall()


            print("\nSearch Results")
            print("-" * 60)

            if len(records) == 0:

                print("No students found.")

            else:

                for student in records:

                    print(
                        "ID:", student[0],
                        "| Name:", student[1],
                        "| Age:", student[2],
                        "| Email:", student[3]
                    )


        except sqlite3.Error as e:

            print("Search error:", e)


    # ========================================================
    # 32. PAGINATION USING LIMIT AND OFFSET
    # ========================================================

    def pagination(self, page=1, records_per_page=3):

        try:

            offset = (
                page - 1
            ) * records_per_page


            self.cursor.execute("""
                SELECT *
                FROM students

                ORDER BY student_id

                LIMIT ? OFFSET ?
            """, (
                records_per_page,
                offset
            ))


            records = self.cursor.fetchall()


            print(
                "\nPage:",
                page,
                "| Records:",
                records_per_page
            )

            print("-" * 60)


            if not records:

                print("No records found.")

            else:

                for student in records:

                    print(
                        "ID:", student[0],
                        "| Name:", student[1],
                        "| Age:", student[2],
                        "| Email:", student[3]
                    )


        except sqlite3.Error as e:

            print("Pagination error:", e)


    # ========================================================
    # 33. CREATE INDEXES
    # ========================================================

    def create_indexes(self):

        try:

            # Index on student name
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_student_name
                ON students(name)
            """)


            # Index on student age
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_student_age
                ON students(age)
            """)


            # Index on course name
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_course_name
                ON courses(course_name)
            """)


            # Index on enrollment student_id
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_enrollment_student
                ON enrollments(student_id)
            """)


            self.conn.commit()

            print("\nIndexes created successfully.")


        except sqlite3.Error as e:

            self.conn.rollback()

            print("Index error:", e)


    # ========================================================
    # 33. INVESTIGATE INDEX EFFECT USING EXPLAIN QUERY PLAN
    # ========================================================

    def investigate_index(self):

        try:

            print("\nQuery Plan After Creating Index")
            print("-" * 60)


            self.cursor.execute("""
                EXPLAIN QUERY PLAN
                SELECT *
                FROM students
                WHERE name = ?
            """, ("Anitha",))


            result = self.cursor.fetchall()


            for row in result:

                print(row)


        except sqlite3.Error as e:

            print("Query plan error:", e)


    # ========================================================
    # 34. TRANSACTION - INSERT MULTIPLE STUDENTS
    # ========================================================

    def transaction_insert(self, students):

        try:

            self.conn.execute("BEGIN")


            for student in students:

                self.cursor.execute("""
                    INSERT INTO students
                    (name, age, email)
                    VALUES (?, ?, ?)
                """, student)


            self.conn.commit()

            print(
                "\nTransaction completed successfully."
            )


        except sqlite3.Error as e:

            self.conn.rollback()

            print(
                "\nTransaction failed."
            )

            print(
                "All changes rolled back."
            )

            print(
                "Error:",
                e
            )


    # ========================================================
    # 34. TRANSACTION - UPDATE MULTIPLE STUDENTS
    # ========================================================

    def transaction_update(self, updates):

        try:

            self.conn.execute("BEGIN")


            for update in updates:

                self.cursor.execute("""
                    UPDATE students

                    SET age = ?,
                        name = ?

                    WHERE student_id = ?
                """, (
                    update[1],
                    update[2],
                    update[0]
                ))


            self.conn.commit()

            print(
                "\nMultiple student updates committed."
            )


        except sqlite3.Error as e:

            self.conn.rollback()

            print(
                "\nUpdate transaction failed."
            )

            print(
                "All changes rolled back."
            )

            print(
                "Error:",
                e
            )


    # ========================================================
    # CLOSE DATABASE
    # ========================================================

    def close(self):

        self.conn.close()

        print("\nDatabase connection closed.")


# ============================================================
# MAIN PROGRAM
# ============================================================

db = Database()


# ============================================================
# SAMPLE STUDENTS
# ============================================================

students = [
    ("Anitha", 20, "anitha@gmail.com"),
    ("Arun", 21, "arun@gmail.com"),
    ("Bhanu", 19, "bhanu@gmail.com"),
    ("Charan", 22, "charan@gmail.com"),
    ("Deepa", 20, "deepa@gmail.com"),
    ("Eshwar", 21, "eshwar@gmail.com"),
    ("Farah", 19, "farah@gmail.com"),
    ("Gopi", 23, "gopi@gmail.com"),
    ("Harsha", 20, "harsha@gmail.com"),
    ("Akhil", 21, "akhil@gmail.com")
]


# Insert students safely
db.transaction_insert(students)


# ============================================================
# SAMPLE COURSES
# ============================================================

courses = [
    ("Python", 3),
    ("Java", 4),
    ("SQL", 2),
    ("Web Development", 5)
]


for course in courses:

    db.add_course(
        course[0],
        course[1]
    )


# ============================================================
# SAMPLE ENROLLMENTS
# ============================================================

db.enroll_student(
    1,
    1,
    "2026-08-01"
)

db.enroll_student(
    2,
    2,
    "2026-08-02"
)

db.enroll_student(
    3,
    1,
    "2026-08-03"
)

db.enroll_student(
    4,
    2,
    "2026-08-04"
)

db.enroll_student(
    5,
    3,
    "2026-08-05"
)

db.enroll_student(
    6,
    3,
    "2026-08-06"
)

db.enroll_student(
    7,
    4,
    "2026-08-07"
)


# ============================================================
# 27. JOIN
# ============================================================

db.student_course_join()


# ============================================================
# 28. STUDENTS NOT ENROLLED
# ============================================================

db.students_without_course()


# ============================================================
# 29. STUDENTS IN EACH COURSE
# ============================================================

db.students_per_course()


# ============================================================
# 30. CRUD
# ============================================================

print("\n========== CRUD DEMO ==========")

db.display_students()


# UPDATE
db.update_student(
    1,
    "Anitha Updated",
    21,
    "anitha_updated@gmail.com"
)


# DELETE
# Commented so that the sample data remains available.
# db.delete_student(10)


# ============================================================
# 31. MULTIPLE FILTER SEARCH
# ============================================================

print("\n========== MULTIPLE FILTER SEARCH ==========")

db.search_students(
    name="a",
    min_age=20,
    max_age=22
)


# ============================================================
# 32. PAGINATION
# ============================================================

print("\n========== PAGINATION ==========")

db.pagination(
    page=1,
    records_per_page=3
)

db.pagination(
    page=2,
    records_per_page=3
)

db.pagination(
    page=3,
    records_per_page=3
)


# ============================================================
# 33. INDEXES
# ============================================================

print("\n========== INDEX ==========")

db.create_indexes()

db.investigate_index()


# ============================================================
# 34. TRANSACTION - MULTIPLE UPDATE
# ============================================================

print("\n========== TRANSACTION UPDATE ==========")

updates = [

    (2, 22, "Arun Updated"),

    (3, 20, "Bhanu Updated"),

    (4, 23, "Charan Updated")
]


db.transaction_update(updates)


# ============================================================
# DISPLAY FINAL DATA
# ============================================================

print("\n========== FINAL STUDENT DATA ==========")

db.display_students()


# ============================================================
# CLOSE DATABASE
# ============================================================

db.close()