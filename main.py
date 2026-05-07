import sqlite3
def connect_db():
    try:
        conn=sqlite3.connect("students.db")
        return conn
    except Exception as e:
        print("Error",e)
        
    

def create_student():
    conn = None
    try:
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        reg INTEGER UNIQUE,
        age INTEGER,
        dept TEXT,
        cgpa REAL
        )
        """)

        conn.commit()
        print("Database Ready.")
    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()

def display_student(row):

    print("-" * 30)
    print("Id:", row[0])
    print("Name:", row[1])
    print("Reg_no:", row[2])
    print("Age:", row[3])
    print("Department:", row[4])
    print("CGPA:", row[5])

def add_student():
    conn = None
    try:
        name=input("Enter ur name:")
        reg=int(input("Enter ur reg no:"))
        age=int(input("Enter ur age:"))
        dept=input("Enter ur dept:")
        cgpa=float(input("Enter ur cgpa:"))
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("""
        INSERT INTO students(name,reg,age,dept,cgpa)
        VALUES(?,?,?,?,?)
        """,(name,reg,age,dept,cgpa))
        
        conn.commit()
        print("Added Successfully.")
    except sqlite3.IntegrityError:
        print("Register number already exists.")
    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()

def view_students():
    conn = None
    try:
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows=cursor.fetchall()
        count=0
        if not rows:
            print("Details Not Found.")
            return
            
        for row in rows:
            count+=1
            print("\nStudent Detail:",count)
            display_student(row)

    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()

def update_student():
    conn = None
    try:
        ch=input("What do you want to change:")
        if(ch=="name" or ch=="dept"):
            a=input(f"Enter new {ch}:")
        elif(ch=="age" or ch=="reg"):
            a=int(input(f"Enter new {ch}:"))
        elif(ch=="cgpa"):
            a=float(input(f"Enter new {ch}:"))
        else:
            print("Invalid!,please enter a valid details to change.")
            return
            
        reg=int(input("Enter their reg:"))
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute(f"""
        UPDATE students
        SET {ch}=?
        WHERE reg=?
        """,(a,reg))

        conn.commit()
        if cursor.rowcount > 0:
            print("Updated Successfully.")
        else:
            print("Student Not Found.")
    except sqlite3.IntegrityError:
        print("Register number already exists.")
    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()

def delete_student():
    conn = None
    try:
        a=int(input("Enter reg:"))
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("""
        DELETE FROM students
        WHERE reg=?
        """,(a,))
        conn.commit()

        if cursor.rowcount > 0:
            print("Deleted Successfully.")
        else:
            print("Student Not Found.")

    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()

def search_student():
    conn = None
    try:
        reg=int(input("Enter a reg:"))
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("""
        SELECT * FROM students
        WHERE reg=?
        """,(reg,))

        row=cursor.fetchone()
        
        if not row:
            print("Student Not Found")
            
        else:
            display_student(row)

    except Exception as e:
        print("Error",e)
    finally:
        if conn:
            conn.close()


create_student()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")
        


        
        
        


        
        
        
        
    
    
        
