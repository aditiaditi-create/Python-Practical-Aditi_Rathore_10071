# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"
                f"{type(self).__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):                       # overriding
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 75 else self.attendance_pct / 100
        return self.base_salary * factor


def payroll_report(staff):
    print("\n" + "=" * 62)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<18}{'Salary':>10}")
    print("=" * 62)
    total = 0
    for emp in staff:                                  # polymorphism
        sal = emp.calculate_salary()
        total += sal
        print(emp.display_info() + f"{sal:>10.2f}")
    print("-" * 62)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<48}{total:>10.2f}")


def main():
    staff = [
        FullTimeEmployee(1, "Amit", "CS", 50000, 20, 10, 5000),
        FullTimeEmployee(2, "Neha", "Maths", 60000, 20, 10, 8000),
        PartTimeEmployee(3, "Rohit", "Physics", 500, 80),
        PartTimeEmployee(4, "Sara", "CS", 650, 60),
        Intern(5, "Kunal", "CS", 12000, 90),
        Intern(6, "Pooja", "Maths", 10000, 60),
    ]
    payroll_report(staff)

    print("\nAdd a new employee? (y/n): ", end="")
    if input().strip().lower() == "y":
        kind = input("Type (full/part/intern): ").strip().lower()
        eid = int(input("ID: "))
        name = input("Name: ")
        dept = input("Department: ")
        if kind == "full":
            staff.append(FullTimeEmployee(eid, name, dept, float(input("Base salary: ")),
                                          bonus=float(input("Bonus: "))))
        elif kind == "part":
            staff.append(PartTimeEmployee(eid, name, dept, float(input("Hourly rate: ")),
                                          float(input("Hours worked: "))))
        elif kind == "intern":
            staff.append(Intern(eid, name, dept, float(input("Stipend: ")),
                                float(input("Attendance %: "))))
        else:
            print("Unknown type.")
        payroll_report(staff)


if __name__ == "__main__":
    main()
