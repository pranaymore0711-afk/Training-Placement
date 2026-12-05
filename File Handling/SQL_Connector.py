"""import mysql.connector 
from mysql.connector import Error

try:
    connection = mysql.connector.connect (
        host = "localhost",
        user = "root",
        password = "root123",
        database = "employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor() 
        #insert_query = "INSERT INTO Employees(FirstName, LastName, Email, salary, Gender, DepartmentID)Values('Rohit','Sharma','RS@45.com',100000,'M',1)"
        #cursor.execute(insert_query)
        #connection.commit()
        insert_query = INSERT INTO departments
                          (departmetid,departmentname,location)
                           VALUES(%s,%s,%s)   
    values = ("11","AIML","MUMBAI")     
    cursor.execute(insert_query,values)
    connection.commit()

except Error as e:
    print(f"Error occured: {e}")

finally:
    if connection in locals() and connection.is_connected():
        cursor.close()
        connection.close()"""

'''import mysql.connector
from mysql.connector import Error

try: 
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()'''

        # INSERT ONE EMPLOYEE
''' insert_query = """INSERT INTO Employees
        (FirstName, LastName, Email, salary, Gender, DepartmentID)
        VALUES (%s, %s, %s, %s, %s, %s)"""

        employee_values = (
            "Rohit", "Sharma", "SR@45.com", 100000, "M", 1
        )

        cursor.execute(insert_query, employee_values)
        connection.commit()

        print("Employee inserted successfully!")

        # INSERT MULTIPLE DEPARTMENTS
        insert_query = """INSERT INTO departments
        (DepartmentName, Location)
        VALUES (%s, %s)"""

        department_values = [
            ("CY", "MUMBAI"),
            ("MECH", "PUNE"),
            ("CV", "NASHIK")
        ]

        cursor.executemany(insert_query, department_values)
        connection.commit()

        print("Departments inserted successfully!")

        # UPDATE EMPLOYEE
        update_query = """UPDATE Employees
                          SET LastName = %s
                          WHERE FirstName = %s"""

        cursor.execute(update_query, ("Kholi", "Rohit"))
        connection.commit()

        print("Employee updated successfully!")'''

''' delete_query_parent = """DELETE FROM employee_project
                        WHERE EmployeeID = 1 """
    cursor.execute(delete_query_parent)
    connection.commit()'''

'''    delete_query_child = """DELETE FROM employee_project
                            WHERE EmployeeID = 1 """
    cursor.execute(delete_query_child)
    connection.commit()

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        '''

import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()

        # DELETE CHILD RECORD
        delete_query_child = """
            DELETE FROM employee_project
            WHERE EmployeeID = %s
        """

        '''cursor.execute(delete_query_child, (1,))
        connection.commit()

        print("Child records deleted successfully!")'''
        cursor.execute("""select e.FirstName,ep.EmployeeID
                            from Employees e
                            inner join Employee_Project ep
                            on e.EmployeeID = ep.EmployeeID""")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()