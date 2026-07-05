from flask import json

from save import save_data


def Decorator(func):
    def wrapper_func():
        print("Now calling",func.__name__)

        return func()
    return wrapper_func



@Decorator
def add_employee():
    from database import employee
    emp = {}

    # Employee ID

    emp_id = int(input("Enter Employee ID : "))
    flag = False

    if emp_id <= 0:
        flag = True

    while flag:
        print("Employee id can not be negative or zero!")
        emp_id = int(input("please Enter Employee ID : "))

        if emp_id > 0:
            flag = False
            
            

    if employee != []:
            for e in employee:
                if e["Employee_ID"] == emp_id:
                    flag = True
                    while flag:
                        print("User id already present")
                        emp_id = int(input("please Enter Employee ID : "))
                        
                        if emp_id <= 0 or e["Employee_ID"] == emp_id:
                            print("Employee id is not valid or already present!")
                            flag = True
                        else:
                            flag = False
    
    emp["Employee_ID"] = emp_id

    # Adding Salary To the employee table

    
    try:
        while True:
            salary = float(input("Salary: "))
            if salary > 0:
                emp["Salary"] = salary
                break
            print("Invalid Salary! Please enter a valid salary.")
    except ValueError:
        print("Invalid Salary type!")
        return None
        
    

    # try:
    #     salary = float(input("Salary: "))
    #     s = False
        
    #     if salary <= 0:
    #         s = True
    #     while s:
    #         print("Invalid Salary!")
    #         salary = float(input("please Enter valid Salary : "))

    #         if salary > 0:
    #             s = False
    #     emp["Salary"] = salary
    # except ValueError:
    #     print("Invalid Salary type!")
    #     return None
        


    # Department
    try:
        department = str(input("Department: ")).strip().upper()
        if not department:
            print("Department cannot be empty!")
            return None
        
        if not  department.isalpha():
            print("department must be string")
            department = str(input("please enter valid Department name: ")).strip().upper()
        emp["Department"] = department
    except  ValueError:
        print("Invalid Department type!")
        return None


    # Name
    try:
        name = str(input("Name: ")).strip()
        if not name:
            print("Name cannot be empty!")
            return None
        
        if not  name.isalpha():
            print("name must be string")
            name = str(input("please enter valid employee name: ")).strip().upper()
        emp["Name"] = name
    except ValueError:
        print("Invalid name type!")
        return None
    
    # Age
    while True:
        age = int(input("Age: "))
        if age >= 18:
            emp["Age"] = age
            break
            
        
        print("Employee must be at least 18 years old.")
        

    # Email
    
    

    while True:
        email = input("Email: ").strip()
        if email.endswith('@gmail.com'):
            emp["Email"] = email
            break
        print("Invalid Email! please enter valid email address")
    


    employee.append(emp)

    with open("employees.json", "w") as f:
        json.dump(employee, f, indent=4)

    print("Employee added successfully!")
    # return emp
    save_data()

@Decorator
def update_employee():
    from database import employee
    emp_id = int(input("Enter Employee ID to update: "))
    print("\n1. Salary")
    print("2. Department")
    print("3. Age")
    print("4. Email")

    choice = int(input("\nEnter Choice : "))
    

    if choice not in [1, 2, 3, 4]:
        print("Invalid choice.")
        return

    try:
        with open('employees.txt', 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File not found.")
        return
    
    for i in employee:
        if i["Employee_ID"] == emp_id:
            if choice == 1:
                new_salary = input("Enter New Salary : ")
                i["Salary"] = new_salary
            elif choice == 2:
                new_department = input("Enter New Department : ").strip().upper()
                i["Department"] = new_department
            elif choice == 3:
                new_age = int(input("Enter New Age : "))
                i["Age"] = new_age
            elif choice == 4:
                new_email = input("Enter New Email : ")
                i["Email"] = new_email
            
            with open('employees.txt', 'w') as file:
                file.write(f"{employee}\n")



@Decorator
def delete_func():
    from database import employee
    print("enter user id you want to delete")
    user_id = int(input("User id"))

    for i , person in enumerate(employee):

        if user_id == person['Employee_ID']:
            print(" Are you sure? (Y/N) :")

            r = str(input("Y/N")).strip().upper()


            if r == "Y" :
                del employee[i]
                print("User deleted successsfully.")

            else:
                print("Deletion failed.") 

            break
    else:
        print("User id not found.")

@Decorator
def exit_func():
    print("Exiting the program...")
    

    

