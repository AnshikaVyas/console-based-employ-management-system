## Task 7: Salary Report

# Display:

# * Highest Salary
# * Lowest Salary
# * Average Salary
# * Total Salary
# * Total Employees

# ### Example

# ```text
# ============= Salary Report =============

# Highest Salary : 85000
# Lowest Salary  : 32000
# Average Salary : 52000
# Total Salary   : 260000
# Total Employees: 5




def salary_report():
    from database import employee
    #
    print("salary report")
    if len(employee) <= 0:
        print("No Employee Found")
        return
    salary = [i["Salary"] for i in employee]
    print("Highest Salary :", max(salary))
    print("Lowest Salary :", min(salary))
    print("Average Salary :", (sum(salary) // len(salary)))
    print("Total Salary :", sum(salary))
    print("Total Employee :", len(salary))


def department_report():
    from database import employee
    result ={}

    for emp in employee:
        dep = emp["Department"]
        if dep in result:
            result[dep] += 1
        else:
            result[dep] = 1

    for dep,count in result.items():
        print(f" {dep} : {count} Employees")

    

    




