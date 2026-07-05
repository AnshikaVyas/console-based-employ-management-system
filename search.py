from database import employee
def  search_emp():
    emp_id = int(input("Enter Employee ID to search: "))
    for emp in employee:
        if emp["Employee_ID"] == emp_id:
            print("Employee found:")
            print(emp)
            return
    print("Employee not found")