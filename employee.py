employees = []

def add_employee(emp_id, name, department, salary):
    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }
    employees.append(employee)
    print("employee added successfully")

def view_employees():
    for employee in employees:
        print(employee)

def search_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            print(employee)
            return
    print("employee not found")