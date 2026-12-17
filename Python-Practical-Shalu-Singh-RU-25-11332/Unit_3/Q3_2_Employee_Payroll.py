# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<8} {self.name:<15} "
                f"{self.department:<15} Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []
n = int(input("How many employees? "))

for i in range(n):
    print("\n1. Full-time  2. Part-time  3. Intern")
    kind = input(f"Employee {i + 1} type: ")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")

    if kind == "1":
        base = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, department, base, hra, da, bonus))
    elif kind == "2":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
    elif kind == "3":
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance factor (0 to 1): "))
        if not 0 <= attendance <= 1:
            print("Attendance factor must be between 0 and 1. Employee skipped.")
            continue
        employees.append(Intern(emp_id, name, department, stipend, attendance))
    else:
        print("Invalid type. Employee skipped.")

print("\n----- MONTHLY PAYROLL REPORT -----")
print(f"{'ID':<8} {'Name':<15} {'Department':<15} Salary")
print("-" * 65)
total_expenditure = 0
for employee in employees:  # Polymorphic method call
    print(employee.display_info())
    total_expenditure += employee.calculate_salary()
print("-" * 65)
print(f"Total monthly expenditure: Rs. {total_expenditure:,.2f}")
