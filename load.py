def load_data():
    from database import employee
    import json
    with open('employees.json', 'r') as file:
        return json.load(file)
    print("Data loaded successfully from employees.json")


employee = load_data()

print(employee)