
from mysql import connector

conn = connector.connect(
    user="root",
    password="root",
    host="localhost", 
    port=3306, 
    database="company_db"
)

cursor = conn.cursor()

# emp_id = int(input("Enter ID: "))
# emp_name = input("Enter name: ")
# dep = input("Enter Department: ") 
# exp = int(input("Enter exp: "))
# salary = int(input("Enter salary: "))
# city = input("Enter city: ")

# query = """
# INSERT INTO employee
# (emp_id, emp_name, department, experience, salary, city)
# VALUES (%s, %s, %s, %s, %s, %s)
# """

# values = (emp_id, emp_name, dep, exp, salary, city)

# cursor.execute(query, values)

id = int(input("enter id : "))
new_salary= eval(input("enter salary : "))
query = "update "

conn.commit()

# print("Employee record inserted successfully!")




cursor.close()
conn.close()
