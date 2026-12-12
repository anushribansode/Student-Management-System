import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR PASSWORD",
        database="student_db"
    )


def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    email = input("Enter Email: ")
    course = input("Enter Course: ")

    query = """INSERT INTO students
    (name, age, email, course)
    VALUES (%s, %s, %s, %s)"""

    cursor.execute(query, (name, age, email, course))
    conn.commit()

    print("Student Added Successfully!")

    cursor.close()
    conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    for student in cursor.fetchall():
        print(student)

    cursor.close()
    conn.close()


def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID: "))
    email = input("Enter New Email: ")

    query = "UPDATE students SET email=%s WHERE student_id=%s"

    cursor.execute(query, (email, student_id))
    conn.commit()

    print("Student Updated Successfully!" if cursor.rowcount else "Student ID Not Found!")

    cursor.close()
    conn.close()


def delete_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE student_id=%s",
        (student_id,)
    )

    conn.commit()

    print("Student Deleted Successfully!" if cursor.rowcount else "Student ID Not Found!")

    cursor.close()
    conn.close()


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")