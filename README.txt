 EMPLOYEE MANAGEMENT SYSTEM


Requirements
--------------
Make sure you have:

Python 3.8+
sqlite3 (included with Python)
getpass module (included with Python)

No external libraries are required.
---------------------------------------
 How to Run the Project
1. Download / Extract the project
---------------------------------------
Put the .py file in any folder.

2. Open Terminal / CMD
---------------------------------------
Navigate to the project location:

cd path/to/project

3. Run the script
python Employee_Management.py
--------------------------------
4. The database will auto-create
---------------------------------
If this is your first time running the project, it will automatically create:

users

employees

department

salary

attendance

tables inside Employee_Management.db.

🔐 First Step: Create Admin User
---------------------------------
Since the database starts empty, you must create an admin:

When prompted:

Login
Enter your username:


Since no user exists, login will fail.
---------------------------------------
Go back and choose:

1 - Register new user
----------------------

Enter:

Role: admin
Username: yourname
Password: yourpassword


Then log in using this admin account.
---------------------------------------
 Role Permissions
Admin

Full access to:

Users

Employees

Salary

Attendance

Departments

Manager

Can:
-----
View/update employees

Add/view/update salary

Add/view/update attendance

Cannot:
--------
Manage users

Delete employees

Delete departments

Employee

Can:
------
View own employee details

View own salary records

Cannot:
---------
Edit anything

Database File

A file named:

Employee_Management.db
-----------------------

will be created in the same folder automatically.

You can open it using DB Browser for SQLite if needed.
