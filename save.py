import json

def save_data():
    from database import employee
    with open('employees.json', 'w') as file:
        json.dump(employee, file)
    print("Data saved successfully to employees.json")

save_data()