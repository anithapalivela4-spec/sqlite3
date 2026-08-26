import sqlite3
a = sqlite3.connect("college.db")
c = a.cursor()
c.execute("""
create table if not exists student (
id integer primary key,
name text,
course text,
marks integer
)
""")
c.execute("Delete from student")
students = [
    (1,"Anu","CCN",95),
    (2,"Binnu","CME",90),
    (3,"Reshma","CCN",89),
    (4,"Kallu","ECE",85),
    (5,"prasad","ECE",90)
]
c.executemany("""
insert into student values(?, ?, ?, ?)
""", students)
a.commit()
c.execute("select * from student")
rows = c.fetchall()
for row in rows:
    print(row)

print("\nStudent names:")
c.execute("select name from student")
rows = c.fetchall()
for row in rows:
    print(row)

print("\nstudent in CCN course:")
c.execute("select * from student where course = 'CCN'")
rows = c.fetchall()
for row in rows:
    print(row)

id = 2
print("\nstudent with ID", id)
c.execute("select * from student where id = ?", (id,))
row = c.fetchone()
if row:
    print(row)
else:
    print("student not found")


id = 1
marks = 95
c.execute("""
update student
set marks = ?
where id = ?
""", (marks, id))
a.commit()
print("\nAfter updating marks:")
c.execute("select * from student")
rows = c.fetchall()
for row in rows:
    print(row)

id = 5
c.execute("Delete from student where id = ?", (id,))
a.commit()
print("\nAfter deleting student:")
c.execute("select * from student")
rows = c.fetchall()
for row in rows:
    print(row)
a.close()