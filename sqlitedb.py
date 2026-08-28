import sqlite3
connection = sqlite3.connect("school.db")
cursor = connection.cursor()
# null - the database cannever be empty
# primary key
# autoincrement - the indexes are auto increamented
cursor.execute("""CREATE TABLE IF NOT EXISTS students(

id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
age INTEGER,
grade TEXT

)""")
# cursor.execute("""INSERT INTO students(name,age,grade)VALUES("cleopas", 30,"1st" )""")
# cursor.execute("""INSERT INTO students(name,age,grade)VALUES("rebecca", 20,"")""")
# cursor.execute("""SELECT * FROM students""")
# rows = cursor.fetchall()
# connection.commit()
# connection.close()
# for row in rows:
    # print(row)
# cursor.execute("SELECT * FROM students WHERE age = 20")
cursor.execute("UPDATE students SET grade = '5th' WHERE id = 1")
cursor.execute("DELETE FROM students WHERE id = 7")
connection.commit()
connection.close()
print("done")

