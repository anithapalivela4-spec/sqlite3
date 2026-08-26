import sqlite3
a = sqlite3.connect("student.db")
c = a.cursor()
c.execute("""
create table if not exists Student(
id integer,
name text,
fee integer
)
""")
c.execute(""" insert into student values(1,'Binnu',10000)""")
a.commit()
c.execute("select * from student")

for i in c.fetchall():
    print(i)