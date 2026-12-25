def calculate_salary(basic_salary, bonus, deductions):
    total_salary = basic_salary + bonus - deductions
    return total_salary

def display_salary(name, basic_salary, bonus, deductions):
    total = calculate_salary(basic_salary, bonus, deductions)
    print("employee:", name)
    print("total salary:", total)