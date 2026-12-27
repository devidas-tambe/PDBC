
from mysql import connector
 
try:
    conn = connector.connect( 
        user="root",
        password="root",
        host="localhost", 
        port=3306
    )

    print("MySQL Connected Successfully!")

    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES")

    result = cursor.fetchall()

    print("\nAvailable Databases:")
    for database in result:
        print(database[0])

    cursor.close()
    conn.close()

except connector.Error as e:
    print("Error:", e)
