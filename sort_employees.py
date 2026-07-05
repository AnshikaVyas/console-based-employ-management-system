from view_Employees import view_emp


def sort_emp():
    from database import employee
    print("Sort by what?")
    print("1 : sort by Name ")
    print("2 : sort by salary")
    print("3 : sort by Age")
    print("4 : sort by Department")


    choice = int(input("Enter choice: "))

    lst = {
        1 : lambda emp: emp["Name"].lower(),
        2:  lambda emp: emp["Salary"],
        3:  lambda emp: emp["Age"],
        4:  lambda emp: emp["Department"].lower()
    }

    print

    if choice not in lst:
        print("Invalid choice")
        return
    
    employee.sort(key = lst[choice])
    print("Employee sorted successfully !")

    for e in employee:
        print(e)
    
    view_emp()