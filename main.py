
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


def main():
    print("Welcome to Employee Management System!")

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Add Employee feature is coming soon!")

        elif choice == "2":
            print("View Employees feature is coming soon!")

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
