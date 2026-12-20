# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 3 | Question: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Department: {self.department}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 8000, 5000, 3000),
    PartTimeEmployee("E102", "Diya", "Design", 500, 60),
    Intern("E103", "Kabir", "AI Lab", 12000, 0.90),
    FullTimeEmployee("E104", "Meera", "HR", 28000, 7000, 4500, 2000)
]

print("\n--- MONTHLY PAYROLL REPORT ---")
total_expenditure = 0
for employee in employees:
    employee.display_info()
    salary = employee.calculate_salary()  # polymorphic method call
    print(f"Monthly salary: Rs. {salary:,.2f}\n")
    total_expenditure += salary
print(f"Total monthly expenditure: Rs. {total_expenditure:,.2f}")
