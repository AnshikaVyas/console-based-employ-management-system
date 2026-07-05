# from prettytable import PrettyTable
# table = PrettyTable()
# table.field_names = ["ID"  ,    "Name"  ,"Age" ,  "Department" ,  "Salary"  ,  "Skills"   , "Email"]

# # for key, value in emp.items():
# #     table.add_row([key, value])



# print(table.get_string(fields=["ID"  , "Name"  ,"Age" ,  "Department" ,  "Salary"  ,  "Skills"   , "Email"]))  

# view_emp()
# print(employee)


def view_emp():
    from prettytable import PrettyTable
    from database import employee

    table = PrettyTable()

    table.field_names = [
    "Employee_ID", "Name", "Age", "Department",
    "Salary", "Email"
    ]

    for emp in employee:
        table.add_row([
        emp["Employee_ID"],
        emp["Name"],
        emp["Age"],
        emp["Department"],
        emp["Salary"],
        
        emp["Email"]
        ])

    # table = load_data()

    print(table)
