"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 3
Question Number: 3.2
"""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              "Monthly salary:", round(self.calculate_salary(), 2))

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100

employees = [
    FullTimeEmployee(101, "Aman", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Riya", "HR", 300, 60),
    Intern(103, "Karan", "IT", 10000, 90)
]

total = 0
print("--- Monthly Payroll Report ---")
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()

print("Total monthly expenditure:", round(total, 2))
