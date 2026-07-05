# from Add_Employee import add_employee
# from view_Employees import v
# from view_Employees import view_emp

from crud_operations import add_employee , delete_func, exit_func , update_employee
from save import save_data
from view_Employees import view_emp
from sort_employees import sort_emp
from reports import salary_report , department_report
from search import search_emp
import time

print("Welcome to Employee Management System")

print("Please enter your query")
print("Please enter 1 for Adding the Employees : ")
print("Please enter 2 for Viweing the employee: ")
print("Please enter 3 for deleting the employee: ")
print("Please enter 4 for sorting the employees:")
print("Please entern= 5 for updating the employees:")
print("pleasae enter 6 for salary report : ")
print("pleasae enter 7 for department report : ")
print("pleasae enter 8 for search report : ")
print("pleasae enter 9 for save report : ")
print("pleasae enter 10 for load report : ")
print("Please enter 11 for exit :")



query = int(input("enter query : "))

if query not in range(1, 12):
    print("Invalid query")
    exit()
while True:
    if query == 1 :
        
        add_employee()
        # save_data()
        query = int(input("enter query : "))
    if query == 2:
        
        view_emp()
        
        query = int(input("enter query : "))

    if query == 3:
        
        delete_func()
        query = int(input("enter query : "))

    if query == 4:
        
        sort_emp()
        query = int(input("enter query : "))

    if query == 5:
        
        
        update_employee()
        view_emp()

        query = int(input("enter query : "))

    if query == 6:
        
        salary_report()
        query = int(input("enter query : "))
    if query == 7:
        
        department_report()
        query = int(input("enter query : "))
    if query == 8:
        
        search_emp()
        query = int(input("enter query : "))


    if query == 9:
        exit_func()
        time.sleep(2)
        print("thankyou for using employee management system:)")
        
        break
