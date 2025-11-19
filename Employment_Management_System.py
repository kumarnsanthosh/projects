import sqlite3
import getpass

conn = sqlite3.connect('Employee_Management.db')
cursor = conn.cursor()

# Registering new users

cursor.execute('''
        CREATE TABLE IF NOT EXISTS users(
               user_id INTEGER PRIMARY KEY AUTOINCREMENT,
               username VARCHAR(20) UNIQUE NOT NULL,
               password VARCHAR(20) NOT NULL,
               role TEXT NOT NULL CHECK(role IN('admin', 'manager', 'employee'))
               )
                ''')

cursor.execute('''
                CREATE TABLE IF NOT EXISTS department(
               department_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL
               )
                ''')

cursor.execute('''
                CREATE TABLE IF NOT EXISTS employees(
               employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
               user_id INTEGER NOT NULL,
               first_name TEXT NOT NULL,
               last_name TEXT NOT NULL,
               email TEXT, 
               phone TEXT,
               hire_date TEXT,
               job_title TEXT,
               salary INTEGER,
               department_id INTEGER,
               FOREIGN KEY (user_id) REFERENCES users(user_id),
               FOREIGN KEY (department_id) REFERENCES department(department_id)
               )
                ''')

cursor.execute('''
                CREATE TABLE IF NOT EXISTS attendance(
               attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
               employee_id INTEGER,
               date TEXT,
               status TEXT,
               FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
               )
                ''')

cursor.execute('''
                CREATE TABLE IF NOT EXISTS salary(
               salary_id INTEGER PRIMARY KEY AUTOINCREMENT,
               employee_id INTEGER,
               salary_date TEXT,
               basic_salary INTEGER,
               bonus INTEGER,
               deduction INTEGER,
               net_salary INTEGER,
               FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
               )
                ''')
conn.close()
# register new user

def register_user():
    print("Register")
    try:
        conn = sqlite3.connect('Employee_Management.db')
        cursor = conn.cursor()
        role = input("Enter user role(admin, manager, employee) :").strip().lower()
        username = input("Enter user name :")
        password = getpass.getpass("Enter user password :")
        cursor.execute('''
                   INSERT INTO users(username, password, role) VALUES(?, ?, ?)
                        ''',(username, password, role))
        conn.commit()
        print("Registration Successful!✅")  
    except sqlite3.IntegrityError:
        print("Registration Failed ⚠️, Enter given option (admin, manager, employee)")
    finally:
        conn.close()

   
# Login user

def login_user():
    print("Login")
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    username = input("Enter your username :")
    password = getpass.getpass("Enter your password :")
    cursor.execute('''
                   SELECT user_id, password, role FROM users WHERE username = ?     
                        ''', (username,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        print("Invalid user credentials ⚠️")
        return None, None
    
    db_user_id, db_password, db_role = row
    if password != db_password:
        print("Incorrect password ⚠️")
        return None, None
    print("Login Successful ✅")
    return db_user_id, db_role

# delete user    
        
def delete_user():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, username, role FROM users')
    users = cursor.fetchall()
    print("\nAwailable users :")
    for user in users:
        print(f"User ID: {user[0]}, Username : {user[1]}, Role : {user[2]}")
    user_id  = int(input("Enter user id :"))
    try:
        cursor.execute('''
                    DELETE FROM users WHERE user_id = ?
                    ''', (user_id,))
        print("User deleted ✅")
        conn.commit()
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

     
# Change user password

def update_password():

    try:
        user_id = input("Enter user id :")
        username = input("Enter your username :")
        password = input("Enter your password :")
        conn = sqlite3.connect('Employee_Management.db')
        cursor = conn.cursor()
        cursor.execute('''
                UPDATE users SET username = ?, password = ? WHERE user_id = ?
                    ''', (username, password, user_id))   
        conn.commit() 
        print("User password updated✅")
    except sqlite3.IntegrityError:
        print("Enter valid credential ⚠️")
    except sqlite3.OperationalError:
        print("Database opration error⚠️  , close db browser and try again")
    finally:
        if conn:
            conn.close()




# delete table

def delete_table():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('''
                    DROP TABLE employees;
                    ''')
    conn.commit()
    conn.close()
    print("success")

# Add departments
def add_departments():
    name = input("Enter your department name :")
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('''
                    INSERT INTO department(name ) VALUES(?)
                    ''', (name,))
    conn.commit()
    conn.close()
    print("Department added ✅")

# Add employees

def add_employees():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, username, role FROM users')
    users = cursor.fetchall()
    print("Awailable users :")
    for user in users:
        print(f"User ID: {user[0]}, Username : {user[1]}, Role : {user[2]}")
    user_id = input("user id :")
    first_name = input("first name :")
    last_name = input("last name :")
    email = input("Email :")
    phone = input("Phone :")
    hire_date = input("Hire date :")
    job_title = input("Job title :")
    salary = int(input("Enter salary :"))
    department_id = choose_department(cursor)
    try:
        cursor.execute('''
                    INSERT INTO employees(user_id, first_name, last_name, email, phone, hire_date, job_title, salary, department_id) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (user_id,  first_name, last_name, email, phone, hire_date, job_title, salary, department_id))
        conn.commit()
        print("Data saved ✅")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# add attendance
def attendance():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    employee_id = int(input("Employee ID :"))
    date = input("Date :")
    status = input("Status :")
    try:
        cursor.execute('''
                        INSERT INTO attendance(employee_id, date, status) VALUES(?, ?, ?)
                        ''',(employee_id, date, status))
        conn.commit()
        print("Data saved ✅")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# get employee id using user id from employees table
def get_employee_id(user_id, cursor):
    employee_id = cursor.execute("SELECT employee_id FROM employees where user_id = ?", (user_id,))
    row = cursor.fetchone()
    if row:
        employee_id = row[0]
        return employee_id  
    else:
        print("Could't find employee id")
        return None

# add salary entry to salary table
def add_salary():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT employee_id, first_name, last_name, salary FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        print(f"employee id : {emp[0]}. {emp[1]} {emp[2]} (Basic Salary : {emp[3]})")
    employee_id = int(input("Employee_id :"))
    cursor.execute("SELECT salary FROM employees WHERE employee_id = ?", (employee_id,))
    row = cursor.fetchone()
    if not row:
        print("Employee not found ❌")
        conn.close
        return
    basic_salary = row[0]
    salary_date = input("Salary Date (DD-MM-YYYY):")
    bonus = int(input("Bonus :"))
    deduction = int(input("Deduction :"))
    net_salary = (basic_salary + bonus) - deduction
    try:
        cursor.execute('''
                        INSERT INTO salary(employee_id, salary_date, basic_salary, bonus, deduction, net_salary) VALUES(?, ?, ?, ?, ?, ?)
                        ''',(employee_id, salary_date, basic_salary, bonus, deduction, net_salary))
        conn.commit()
        print("Data saved ✅")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# choose department when register and update employees
def choose_department(cursor):
    cursor.execute("SELECT department_id, name FROM department")
    department = cursor.fetchall()
    print(f"\nAwailable departments :")
    for dept in department:
        print(f"{dept[0]}, {dept[1]}")
    while True:
        try:
            dept_id = int(input("Enter department id : "))
            return dept_id
        except ValueError:
            print("Invalid input, Enter a valid number.")    

# Main run function to run the program

def run():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    user_id, role = login_user()
    employee_id = get_employee_id(user_id, cursor)
    if not role:
        return
    while True:
        if role == 'admin':
            ch = int(input("""
                    --- ADMIN MENU ---

                    USER MANAGEMENT
                    1  - Register new user
                    2  - View users
                    3  - Find user details
                    4  - Delete user

                    DEPARTMENT MANAGEMENT
                    5  - Add department
                    6  - View departments
                    7  - Update department
                    8  - Delete department

                    EMPLOYEE MANAGEMENT
                    9  - Add employee
                    10 - View all employees
                    11 - View employee
                    12 - Update employee
                    13 - Delete employee

                    ATTENDANCE MANAGEMENT
                    14 - Add attendance
                    15 - View all attendance records
                    16 - View attendance by employee
                    17 - Update attendance
                    18 - Delete attendance

                    SALARY MANAGEMENT
                    19 - Add salary
                    20 - View salary by employee
                    21 - View all salary records
                    22 - Update salary
                    23 - Delete salary

                    0  - Logout
                    """))
            
            if ch == 1:
                register_user()
            elif ch == 2:
                users_and_passwords()
            elif ch == 3:
                find_user()
            elif ch == 4:
                delete_user()
            elif ch == 5:
                add_departments()
            elif ch == 6:
                view_departments()
            elif ch == 7:
                update_department()
            elif ch == 8:
                delete_department()
            elif ch == 9:
                add_employees()
            elif ch == 10:
                view_all_employees()
            elif ch == 11:
                view_employee()
            elif ch == 12:
                update_employee()
            elif ch == 13:
                delete_employee_details()
            elif ch == 14:
                add_attendance()
            elif ch == 15:
                view_attendance_record()
            elif ch == 16:
                view_attendance_by_employee()
            elif ch == 17:
                update_attendance_record()
            elif ch == 18:
                delete_attendance()
            elif ch == 19:
                add_salary()
            elif ch == 20:
                view_salary_records_by_employee()
            elif ch == 21:
                view_salary_records()
            elif ch == 22:
                update_salary()
            elif ch == 23:
                delete_salary()
            elif ch == 0:
                print("You have been logged out ✅")
                break
            else:
                print("Enter valid input ⚠️")
        elif role == 'manager':
            print('manager')
            ch = int(input("""
                        1  - View all employees
                        2  - View employee records
                        3  - Update employee details
                        4  - View salary details
                        5  - Add salary details
                        6  - Update salary details
                        7  - View attendance records
                        8  - Add attendance
                        9  - Update attendance
                        
                        """))
            if ch == 1:
                view_all_employees()
            elif ch == 2:
                view_all_employees()
            elif ch == 3:
                update_employee()
            elif ch == 4:
                view_salary_records()
            elif ch == 5:
                add_salary()
            elif ch == 6:
                update_salary()
            elif ch == 7:
                view_attendance_record()
            elif ch == 8:
                add_attendance()
            elif ch == 9:
                update_attendance_record()
                print("Enter valid input ⚠️")
        elif role == 'employee':
            ch = int(input("Select\n1 for view employee details : \n2 for salary details :"))
            if ch == 1:
                data = cursor.execute('''
                        SELECT * FROM employees WHERE user_id = ?
                            ''', (user_id,))
                value = data.fetchone()
                employee_id = get_employee_id(user_id, cursor)
                if not employee_id:
                    break
                if not value:
                    print("error")
                else:
                    print(f"details of employee: \nemployee_id : {employee_id} \ndepartment_id : {value[0]}\nuser_id : {value[1]}\nfirst_name :{value[2]} \nlast_name :{value[3]}\nemail : {value[4]}\nphone : {value[5]}\nhire_date : {value[6]}\njob_title : {value[7]}\nsalary : {value[8]}")
            elif ch == 2:
                cursor.execute("SELECT employee_id FROM employees WHERE user_id = ?", (user_id,))
                data = cursor.fetchone()
                if not data:
                    print("Employee record not found ❌")
                    continue
                employee_id = data[0]

                cursor.execute("""
                                SELECT
                               salary_id,
                               salary_date,
                               basic_salary,
                               bonus,
                               deduction,
                               net_salary
                               FROM salary WHERE employee_id = ?
                                """, (employee_id,))
                salaries = cursor.fetchall()
                if not salaries:
                    print("No salary records ❌")
                    continue

                print("Salary Records")
                for s in salaries:
                    print(f"""
                  + ---------------------- +
                  | Salary ID    : {s[0]}  |
                  | Salary Date  : {s[1]}  |
                  | Basic Salary : {s[2]}  |
                  | Bonus        : {s[3]}  |
                  | Deduction    : {s[4]}  |
                  | Net Salary   : {s[5]}  |
                  + ---------------------- +
                    """)

        else:
            print("You can't access without valid input ⚠️")

#view awailable departments
def view_departments():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('''
            SELECT * FROM department    
    ''')
    departments = cursor.fetchall()
    for dept in departments:
        print(dept[0], dept[1])

# view employee by user _id
def view_employee():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, username, role FROM users')
    users = cursor.fetchall()
    print("\nAwailable users :")
    for user in users:
        print(f"User ID: {user[0]}, Username : {user[1]}, Role : {user[2]}")
    user_id = int(input("Enter user id "))
    data = cursor.execute('''
                        SELECT * FROM employees WHERE user_id = ?
                            ''', (user_id,))
    value = data.fetchone()
    if not value:
        print("No user found")
    else:
        print(f"User found\ndepartment_id : {value[0]}\nuser_id : {value[1]}\nfirst_name :{value[2]} \nlast_name :{value[3]}\nemail : {value[4]}\nphone : {value[5]}\nhire_date : {value[6]}\njob_title : {value[7]}\nsalary : {value[8]}")


# view salary records by employee

def view_salary_records_by_employee():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    print("\nAwailable users :")
    cursor.execute("SELECT employee_id, first_name, last_name, salary FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        print(f"employee id : {emp[0]}. {emp[1]} {emp[2]} (Basic Salary : {emp[3]})")
    employee_id = int(input("Enter employee id :"))
    try:
        data = cursor.execute('''
                        SELECT * FROM  salary WHERE employee_id = ?
                              ''', (employee_id,))
        value = data.fetchone()
        conn.commit()
        if value:
            print("Success")
            print(f"""
                  Salary ID    : {value[0]}
                  Employee ID  : {value[1]}
                  Salary date  : {value[2]} 
                  Basic salary : {value[3]}
                  Bonus        : {value[4]}
                  Deduction    : {value[5]}
                  Net_salary   : {value[6]}
                  """)
        else:
            print("User not found")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()


# update employee details
def update_employee():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    value = cursor.fetchall()
    if not value:
        print("No data found")
    else:
        count = 1
        for val in value:
            print(f"""
                  user_id    : {val[1]}
                  first_name :{val[2]} 
                  last_name  :{val[3]}
                    """)
            count += 1
        user_id = int(input("Enter the user id acount that you want to update :"))
        first_name = input("First name: ")
        last_name = input("Last name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        hire_date = input("Hire date (DD-MM-YYYY-): ")
        job_title = input("Job title: ")
        salary = int(input("Salary: "))

        cursor.execute('''
                        UPDATE employees SET first_name = ?, last_name = ?, email = ?, phone = ?, hire_date = ?, job_title = ?, salary = ? WHERE user_id = ?
                        ''', (first_name , last_name, email, phone, hire_date, job_title, salary, user_id,))
        conn.commit()
        conn.close()
        print("Data Updated ✅")


# delete employee details
def delete_employee_details():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    value = cursor.fetchall()
    if not value:
        print("No data found")
    else:
        count = 1
        for val in value:
            print(f"User found\n{count}\ndepartment_id : {val[0]}\nuser_id : {val[1]}\nfirst_name :{val[2]} \nlast_name :{val[3]}\nemail : {val[4]}\nphone : {val[5]}\nhire_date : {val[6]}\njob_title : {val[7]}\nsalary : {val[8]}")
            count += 1
        user_id = int(input("Enter the user id acount that you want to delete :"))
        cursor.execute('''
                    DELETE FROM employees WHERE user_id = ?
                    ''', (user_id,))
        conn.commit()
        conn.close()
        print("User Deleted ✅")


# update salary details
def update_salary():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT employee_id, first_name, last_name, salary FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        print(f"employee id : {emp[0]}. {emp[1]} {emp[2]} (Basic Salary : {emp[3]})")
    employee_id = int(input("Enter employee id to update :"))
    cursor.execute("SELECT salary FROM employees WHERE employee_id = ?", (employee_id,))
    row = cursor.fetchone()
    if not row:
        print("Employee not found ❌")
        conn.close
        return
    basic_salary = row[0]
    salary_date = input("Salary Date (YYYY-MM-DD):")
    bonus = int(input("Bonus :"))
    deduction = int(input("Deduction :"))
    net_salary = (basic_salary + bonus) - deduction
    try:
        cursor.execute('''
                        UPDATE salary SET salary_date = ?, basic_salary = ?, bonus = ?, deduction = ?, net_salary = ? WHERE employee_id = ?
                        ''',(salary_date, basic_salary, bonus, deduction, net_salary, employee_id))
        conn.commit()
        print("Data saved ✅")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# delete salary details
def delete_salary():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()

    # Show all salary records with employee names
    cursor.execute('''
        SELECT
            s.salary_id,
            s.employee_id,
            e.first_name,
            e.last_name,
            s.salary_date,
            s.basic_salary,
            s.bonus,
            s.deduction,
            s.net_salary
        FROM salary s
        JOIN employees e ON s.employee_id = e.employee_id
    ''')
    data = cursor.fetchall()

    if not data:
        print("No salary records found ❌")
        conn.close()
        return

    print("\n--- Salary Records ---")
    for r in data:
        print(f"""
    Salary ID      : {r[0]}
    Employee ID    : {r[1]}
    Name           : {r[2]} {r[3]}
    Salary Date    : {r[4]}
    Basic Salary   : {r[5]}
    Bonus          : {r[6]}
    Deduction      : {r[7]}
    Net Salary     : {r[8]}
    ----------------------------
        """)

    salary_id = int(input("Enter SALARY ID to delete: "))

    cursor.execute('DELETE FROM salary WHERE salary_id = ?', (salary_id,))

    if cursor.rowcount == 0:
        print("Salary ID not found ❌")
    else:
        print("Salary deleted successfully ✅")
        conn.commit()

    conn.close()


# add attendance entry
def add_attendance():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT employee_id, first_name, last_name FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        print(f"employee id : {emp[0]}. {emp[1]} {emp[2]}")
    employee_id = int(input("Enter employee_id :"))
    date = input("Enter date (DD-MM-YYYY) :")
    status = input("Enter status(absent/present) :")

    try:
        cursor.execute('''
                    INSERT INTO attendance(date, status, employee_id) VALUES(?, ?, ?)
                    ''', (date, status, employee_id))
        conn.commit()
        print("Data saved ✅")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# view attendance of employee
def view_attendance_by_employee():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT employee_id, first_name, last_name FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        print(f"employee id : {emp[0]}. {emp[1]} {emp[2]}")
    employee_id = int(input("Enter employee id :"))
    cursor.execute('''
                SELECT attendance_id, date, status FROM attendance WHERE employee_id = ? ORDER BY date DESC
                ''', (employee_id,))
    data = cursor.fetchall()
    if not data:
        print("Not attendance record found❌")
    else:
        print("Attendance")
        for d in data:
            print(f"""
                    Attendance ID : {d[0]}
                    Date          : {d[1]}
                    Status        : {d[2]}
                    """)
    conn.close()

# update attendance
def update_attendance_record():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    try:
        cursor.execute("""
                    SELECT
                   a.attendance_id,
                   a.employee_id,
                   e.first_name,
                   e.last_name,
                   a.date,
                   a.status
                   FROM attendance a
                   JOIN employees e ON a.employee_id = e.employee_id 
                   ORDER BY a.date DESC 
                   """)
        rows = cursor.fetchall()
        if not rows:
            print("No attendance record found ❌")
            conn.close()
            return
        print("Attendance Records")
        for r in rows:
            print(f"""
                    Attendance ID: {r[0]}
                    Employee ID  : {r[1]}
                    Name         : {r[2]} {r[3]}
                    Date         : {r[4]}
                    Status       : {r[5]}
                    """)
        attendance_id = int(input("Enter attendance id to update: "))
        new_date = input("Enter new date (DD-MM-YYYY) : ")
        new_status = input("Enter new status (present/absent) :")
    
        cursor.execute('''
                    UPDATE attendance SET date = ?, status = ? WHERE attendance_id = ?
                    ''', (new_date, new_status, attendance_id,))
        if cursor.rowcount == 0:
            print("Attendance ID not found ❌")
        else:
            print("Attendance updated ✅")
        conn.commit()
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# view all employees
def view_all_employees():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    if not employees:
        print("\nNo employees found ❌")
        conn.close()
        return

    print("\n--- All Employees ---")
    for emp in employees:
        print(f"""
    Employee ID :  {emp[0]}
    User ID     :  {emp[1]}
    First Name  :  {emp[2]}
    Last Name   :  {emp[3]}
    Email       :  {emp[4]}
    Phone       :  {emp[5]}
    Hire Date   :  {emp[6]}
    Job Title   :  {emp[7]}
    Salary      :  {emp[8]}
    Department  :  {emp[9]}
    -------------------------------
    """)

    conn.close()

# view salary records
def view_salary_records():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()

    cursor.execute('''
        SELECT
            s.salary_id,     
            s.employee_id,   
            e.first_name,    
            e.last_name,     
            s.salary_date,   
            s.basic_salary,  
            s.bonus,         
            s.deduction,     
            s.net_salary     
        FROM salary s
        LEFT JOIN employees e ON s.employee_id = e.employee_id
        ORDER BY s.salary_date DESC
    ''')
    salary = cursor.fetchall()
    if not salary:
        print("\nNo record found ❌")
        conn.close()
        return

    print("\n--- All Salary records ---")
    for s in salary:
        print(f"""
    ------------------------------
    Salary ID   :  {s[0]}
    Employee ID :  {s[1]}
    Name        :  {s[2]} {s[3]}
    pay_date    :  {s[4]}
    basic_salary:  {s[5]}
    bonus       :  {s[6]}
    deduction   :  {s[7]}
    net_salary  :  {s[8]}
    -------------------------------
    """)
    conn.close()
# view attendance record
def view_attendance_record():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    attendance = cursor.fetchall()
    if not attendance:
        print("\nNo record found ❌")
        conn.close()
        return

    print("\n--- All Employees ---")
    for emp in attendance:
        print(f"""
    -------------------------------   
    Attendance ID :  {emp[0]}     
    Employee ID   :  {emp[1]}
    date          :  {emp[2]}
    status        :  {emp[3]}
    -------------------------------
    """)
    conn.close()
        
# usersname and passwords
def users_and_passwords():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('''
                    SELECT * FROM users
                    ''')
    data = cursor.fetchall()
    for d in data:
        print(f'''
              --------------------
              User id   : {d[0]}  
              Username  : {d[1]}
              password  : {d[2]}
              role      : {d[3]}
              --------------------            
              ''')


# find user by user id
def find_user():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, username, role FROM users')
    users = cursor.fetchall()
    print("\nAwailable users :")
    for user in users:
        print(f"User ID: {user[0]}, Username : {user[1]}, Role : {user[2]}")
    user_id  = int(input("Enter user id :"))
    cursor.execute('''
                    SELECT * FROM users WHERE user_id = ?
                    ''', (user_id,))
    data = cursor.fetchall()
    for d in data:
        print(f"""
              -----------------------
                User id    : {d[0]}
                Username   : {d[1]}
                Password   : {d[2]}
                Role       : {d[3]}
              -----------------------
                """)


# update department
def update_department():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM department')
    data = cursor.fetchall()
    for d in data:
        print(f"{d[0]} {d[1]}")
    department_id = int(input("Enter the department id :"))
    name = input("Enter the name of the department to update :")
    try:
        cursor.execute('''
                    UPDATE department SET name = ? WHERE department_id = ?
                    ''', (name,department_id))
        print("Department updated ✅")
        conn.commit()
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# delete department
def delete_department():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM department')
    data = cursor.fetchall()
    for d in data:
        print(f"{d[0]} {d[1]}")
    department_id = int(input("Enter the department id to delete:"))
    try:
        cursor.execute('''
                    DELETE FROM department WHERE department_id = ?
                    ''', (department_id,))
        print("Department deleted ✅")
        conn.commit()
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}⚠️")
    finally:
        conn.close()

# delete attendance entry
def delete_attendance():
    conn = sqlite3.connect('Employee_Management.db')
    cursor = conn.cursor()

    # Fetch attendance records with employee names
    cursor.execute('''
        SELECT
            a.attendance_id,   -- 0
            a.employee_id,     -- 1
            e.first_name,      -- 2
            e.last_name,       -- 3
            a.date,            -- 4
            a.status           -- 5
        FROM attendance a
        JOIN employees e ON a.employee_id = e.employee_id
        ORDER BY a.date DESC, a.attendance_id
    ''')
    rows = cursor.fetchall()

    if not rows:
        print("No attendance records found ❌")
        conn.close()
        return

    print("\n--- Attendance Records ---")
    for r in rows:
        print(f"""
    Attendance ID : {r[0]}
    Employee ID   : {r[1]}
    Name          : {r[2]} {r[3]}
    Date          : {r[4]}
    Status        : {r[5]}
    -------------------------------
    """)

    try:
        attendance_id = int(input("Enter ATTENDANCE ID to delete: "))
    except ValueError:
        print("Invalid input. Enter a number ❌")
        conn.close()
        return

    cursor.execute("DELETE FROM attendance WHERE attendance_id = ?", (attendance_id,))
    if cursor.rowcount == 0:
        print("Attendance ID not found ❌")
    else:
        conn.commit()
        print("Attendance deleted successfully ✅")

    conn.close()


run()

