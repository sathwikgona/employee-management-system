from employee import add_employee, view_employees
from department import add_department, view_departments
from salary import calculate_salary, display_salary

add_employee(1, "sathwik", "cse", 30000)
add_department(1, "computer science")

print("\nemployee details:")
view_employees()

print("\ndepartment details:")
view_departments()

print("\nsalary details:")
display_salary("sathwik", 30000, 5000, 2000)