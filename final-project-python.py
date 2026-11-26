'''
EMPLOYEE PAYROLL MANAGEMENT SYSTEM
'''
DATA_FILE = "payroll_data.txt"

class Employee:
    """Stores employee details and calculates salary."""

    def __init__(self, emp_id, name, department, role, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.role = role
        self.basic_salary = basic_salary
        self.working_days = 26
        self.attendance = 26
        self.bonus = 0.0

    def salary_details(self):
        adjusted_basic = self.basic_salary * self.attendance / self.working_days
        allowance = adjusted_basic * 0.15
        deduction = adjusted_basic * 0.05
        net_salary = adjusted_basic + allowance + self.bonus - deduction

        return adjusted_basic, allowance, deduction, net_salary

    def display(self):
        adjusted_basic, allowance, deduction, net_salary = self.salary_details()

        print("\n" + "=" * 40)
        print("           EMPLOYEE PAYSLIP")
        print("=" * 40)
        print(f"Employee ID       : {self.emp_id}")
        print(f"Name              : {self.name}")
        print(f"Department        : {self.department}")
        print(f"Role              : {self.role}")
        print(f"Basic Salary      : Rs. {self.basic_salary:.2f}")
        print(f"Working Days      : {self.working_days}")
        print(f"Attendance        : {self.attendance}")
        print(f"Adjusted Basic    : Rs. {adjusted_basic:.2f}")
        print(f"Allowance (15%)   : Rs. {allowance:.2f}")
        print(f"Deduction (5%)    : Rs. {deduction:.2f}")
        print(f"Bonus/Incentive   : Rs. {self.bonus:.2f}")
        print("-" * 40)
        print(f"NET SALARY        : Rs. {net_salary:.2f}")
        print("=" * 40)


class FullTimeEmployee(Employee):
    """Full-time employee."""

    def salary_details(self):
        return super().salary_details()


class PayrollSystem:

    def __init__(self):
        self.employees = []
        self.departments = ["HR", "IT", "Finance", "Sales"]
        self.load_data()

    # LOAD DATA
    def load_data(self):
        try:
            with open(DATA_FILE, "r") as file:
                lines = file.readlines()

            for line in lines:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if parts[0] == "D":
                    self.departments = parts[1].split(",")

                elif parts[0] == "E":
                    emp = FullTimeEmployee(
                        parts[1],
                        parts[2],
                        parts[3],
                        parts[4],
                        float(parts[5])
                    )

                    emp.working_days = int(parts[6])
                    emp.attendance = int(parts[7])
                    emp.bonus = float(parts[8])

                    self.employees.append(emp)

        except FileNotFoundError:
            pass

        except (ValueError, IndexError):
            print("Warning: saved data contains invalid information.")

    # SAVE DATA
    def save_data(self):
        with open(DATA_FILE, "w") as file:

            file.write("D|" + ",".join(self.departments) + "\n")

            for emp in self.employees:
                line = (
                    "E|"
                    + emp.emp_id + "|"
                    + emp.name + "|"
                    + emp.department + "|"
                    + emp.role + "|"
                    + str(emp.basic_salary) + "|"
                    + str(emp.working_days) + "|"
                    + str(emp.attendance) + "|"
                    + str(emp.bonus) + "\n"
                )

                file.write(line)

    # FIND EMPLOYEE
    def find_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                return emp
        return None

    # EMPLOYEE REGISTRATION
    def register_employee(self):
        print("\n--- Employee Registration ---")

        emp_id = input("Enter employee ID: ").strip()

        if not emp_id:
            print("Employee ID cannot be empty.")
            return

        if self.find_employee(emp_id):
            print("Employee ID already exists.")
            return

        name = input("Enter employee name: ").strip()
        department = input("Enter department: ").strip()
        role = input("Enter employee role: ").strip()

        if department not in self.departments:
            print("Department not found.")
            print("Available departments:", self.departments)
            return

        try:
            salary = float(input("Enter basic salary (Rs.): "))

            if salary <= 0:
                print("Salary must be greater than zero.")
                return

        except ValueError:
            print("Please enter a valid salary.")
            return

        emp = FullTimeEmployee(emp_id, name, department, role, salary)

        self.employees.append(emp)
        self.save_data()

        print("Employee registered successfully.")

    # ADD DEPARTMENT
    def add_department(self):
        name = input("Enter department name: ").strip()

        if not name:
            print("Department name cannot be empty.")

        elif name in self.departments:
            print("Department already exists.")

        else:
            self.departments.append(name)
            self.save_data()
            print("Department added successfully.")

    # DISPLAY DEPARTMENTS
    def show_departments(self):
        print("\n--- Departments ---")

        for department in self.departments:
            print("-", department)

    # ATTENDANCE
    def update_attendance(self):
        emp = self.get_employee_from_input()

        if not emp:
            return

        try:
            days = int(input("Enter total working days: "))
            attended = int(input("Enter days attended: "))

            if days <= 0 or attended < 0 or attended > days:
                print("Invalid attendance values.")
                return

            emp.working_days = days
            emp.attendance = attended

            self.save_data()
            print("Attendance updated successfully.")

        except ValueError:
            print("Enter whole numbers for attendance.")

    # UPDATE SALARY
    def update_salary(self):
        emp = self.get_employee_from_input()

        if not emp:
            return

        try:
            salary = float(input("Enter new basic salary: "))

            if salary <= 0:
                print("Salary must be greater than zero.")
                return

            emp.basic_salary = salary
            self.save_data()

            print("Basic salary updated successfully.")

        except ValueError:
            print("Please enter a valid salary.")

    # BONUS
    def add_bonus(self):
        emp = self.get_employee_from_input()

        if not emp:
            return

        try:
            bonus = float(input("Enter bonus/incentive: "))

            if bonus < 0:
                print("Bonus cannot be negative.")
                return

            emp.bonus = bonus
            self.save_data()

            print("Bonus updated successfully.")

        except ValueError:
            print("Please enter a valid bonus.")

    # ALLOWANCE AND DEDUCTION
    def show_allowance_deduction(self):
        emp = self.get_employee_from_input()

        if emp:
            adjusted, allowance, deduction, _ = emp.salary_details()

            print(f"Adjusted basic salary: Rs. {adjusted:.2f}")
            print(f"Allowance (15%): Rs. {allowance:.2f}")
            print(f"Deduction (5%): Rs. {deduction:.2f}")

    # NET SALARY
    def show_net_salary(self):
        emp = self.get_employee_from_input()

        if emp:
            emp.display()

    # EMPLOYEE SEARCH
    def search_employee(self):
        emp = self.get_employee_from_input()

        if emp:
            emp.display()

    # GET EMPLOYEE
    def get_employee_from_input(self):
        emp_id = input("Enter employee ID: ").strip()

        emp = self.find_employee(emp_id)

        if emp is None:
            print("Employee not found.")

        return emp

    # PAYROLL SUMMARY
    def payroll_summary(self):
        if not self.employees:
            print("No employees registered yet.")
            return

        print("\n--- Payroll Summary ---")

        total = 0.0

        for emp in self.employees:
            _, _, _, net = emp.salary_details()

            print(
                f"{emp.emp_id} | {emp.name} | "
                f"{emp.department} | Rs. {net:.2f}"
            )

            total += net

        print("-" * 55)
        print(f"Number of employees: {len(self.employees)}")
        print(f"Total payroll: Rs. {total:.2f}")

    # MAIN MENU
    def menu(self):

        while True:

            print("\n===== EMPLOYEE PAYROLL MANAGEMENT SYSTEM =====")
            print("1. Employee Registration")
            print("2. Add Department")
            print("3. Display Departments")
            print("4. Attendance Input")
            print("5. Basic Salary Management")
            print("6. Allowance & Deduction Calculation")
            print("7. Bonus & Incentive")
            print("8. Net Salary Calculation / Payslip")
            print("9. Employee Search")
            print("10. Payroll Summary")
            print("11. Exit")

            choice = input("Enter your choice (1-11): ").strip()

            if choice == "1":
                self.register_employee()

            elif choice == "2":
                self.add_department()

            elif choice == "3":
                self.show_departments()

            elif choice == "4":
                self.update_attendance()

            elif choice == "5":
                self.update_salary()

            elif choice == "6":
                self.show_allowance_deduction()

            elif choice == "7":
                self.add_bonus()

            elif choice == "8":
                self.show_net_salary()

            elif choice == "9":
                self.search_employee()

            elif choice == "10":
                self.payroll_summary()

            elif choice == "11":
                self.save_data()
                print("Data saved. Goodbye!")
                break

            else:
                print("Invalid choice. Please select from 1 to 11.")


# MAIN PROGRAM
if __name__ == "__main__":

    try:
        PayrollSystem().menu()

    except KeyboardInterrupt:
        print("\nProgram stopped.")
