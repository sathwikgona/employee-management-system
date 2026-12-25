departments = []

def add_department(dept_id, dept_name):
    department = {
        "id": dept_id,
        "name": dept_name
    }
    departments.append(department)
    print("department added successfully")

def view_departments():
    for department in departments:
        print(department)