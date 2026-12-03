
# Store employee records in memory
employees = []


def display_menu():
    print("\n================================")
    print("   EMPLOYEE MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")
    print("================================")


# Feature 1: Add Employee
def add_employee():

    print("\n========== ADD EMPLOYEE ==========")

    employee_id = input("Enter Employee ID: ").strip()

    if not employee_id:
        print("Error: Employee ID cannot be empty!")
        return

    # Check whether employee ID already exists
    for employee in employees:
        if employee["id"] == employee_id:
            print("Error: Employee ID already exists!")
            return

    employee_name = input("Enter Employee Name: ").strip()

    if not employee_name:
        print("Error: Employee name cannot be empty!")
        return

    department = input("Enter Department: ").strip()

    if not department:
        print("Error: Department cannot be empty!")
        return

    try:
        salary = float(input("Enter Salary: "))

        if salary < 0:
            print("Error: Salary cannot be negative!")
            return

    except ValueError:
        print("Error: Please enter a valid salary!")
        return

    # Create employee record
    employee = {
        "id": employee_id,
        "name": employee_name,
        "department": department,
        "salary": salary
    }

    # Store employee record
    employees.append(employee)

    print("\nEmployee added successfully!")
    print(f"Employee ID: {employee_id}")
    print(f"Employee Name: {employee_name}")
    print(f"Department: {department}")
    print(f"Salary: {salary}")


# Feature 2: View Employees
def view_employees():

    print("\n========== EMPLOYEE DETAILS ==========")

    # Check whether employee records exist
    if not employees:
        print("No employees found!")
        return

    # Display all employee records
    for employee in employees:

        print("\n--------------------------------")
        print(f"Employee ID: {employee['id']}")
        print(f"Employee Name: {employee['name']}")
        print(f"Department: {employee['department']}")
        print(f"Salary: {employee['salary']}")

    print("\n--------------------------------")
    print(f"Total Employees: {len(employees)}")


def main():

    print("Welcome to Employee Management System!")

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            print("Search Employee feature is coming soon!")

        elif choice == "4":
            print("Update Employee feature is coming soon!")

        elif choice == "5":
            print("Delete Employee feature is coming soon!")

        elif choice == "6":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
