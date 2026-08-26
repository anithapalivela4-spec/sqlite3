import sqlite3
a = sqlite3.connect("emp.db")
c = a.cursor()
c.execute("""
create table if not exists Employee(
id integer,
name text,
fee integer
)
""")
data = [
    (1,'Binni',10000),
    (2,'Anu',20000)
    ]

c.executemany("insert into Employee values(?,?,?)", data)
a.commit()
c.execute(""" 
update Employee set fee = 25000 where name = 'Anu'
""")
a.commit()
c.execute("select * from Employee")

for i in c.fetchall():
    print(i)