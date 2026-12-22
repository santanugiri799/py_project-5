
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def __init__(self, name, age, employee_id="Not assigned", salary=0):

        super().__init__(name, age)

        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print("\nEmployee Details:")
        super().display()
        print("Employee ID:", self.get_employee_id())
        print("Salary: $", self.get_salary(), sep="")

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        print("\nManager Details:")
        super().display()
        print("Department:", self.department)


class Developer(Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("\nDeveloper Details:")
        super().display()
        print("Programming Language:", self.programming_language)


class EmployeeManagementSystem:
    def __init__(self):
        self.people = []
        self.employees = []

    def create_person(self):
        print("\n--- Create a Person ---")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        person = Person(name, age)
        self.people.append(person)

        print(f"\nPerson created with name: {person.name} and age: {person.age}.")

    def employee_id_exists(self, employee_id):
        for employee in self.employees:
            if employee.get_employee_id() == employee_id:
                return True
        return False

    def create_employee(self):
        print("\n--- Create an Employee ---")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")

        if self.employee_id_exists(employee_id):
            print("This Employee ID already exists.")
            return

        salary = float(input("Enter Salary: "))

        employee = Employee(name, age, employee_id, salary)
        self.employees.append(employee)

        print(
        f"\nEmployee created with name: {employee.name}, age: {employee.age}, ID: {employee.get_employee_id()}, Salary: ${employee.get_salary()}."
    )


    def create_manager(self):
        print("\n--- Create a Manager ---")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")

        if self.employee_id_exists(employee_id):
            print("This Employee ID already exists.")
            return

        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        manager = Manager(name, age, employee_id, salary, department)
        self.employees.append(manager)

        print(f"\nManager created with name: {manager.name}, age: {manager.age}, ID: {manager.get_employee_id()}, Salary: ${manager.get_salary()}, Depertment: {manager.department}.")
    def create_developer(self):
        print("\n--- Create a Developer ---")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")

        if self.employee_id_exists(employee_id):
            print("This Employee ID already exists.")
            return

        salary = float(input("Enter Salary: "))
        language = input("Enter Programming Language: ")

        developer = Developer(name, age, employee_id, salary, language)
        self.employees.append(developer)

        print("\nDeveloper created successfully.")

    def show_details(self):
        print("\n--- Choose Details to Show ---")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        print("4. Developer")
        print("5. All Employees")

        choice = input("Enter your choice: ")

        if choice == "1":
            if len(self.people) == 0:
                print("No person records found.")
            else:
                for person in self.people:
                    print("\nPerson Details:")
                    person.display()

        elif choice == "2":
            found = False
            for employee in self.employees:
                if type(employee) == Employee:
                    employee.display()
                    found = True
            if found == False:
                print("No employee records found.")

        elif choice == "3":
            found = False
            for employee in self.employees:
                if isinstance(employee, Manager):
                    employee.display()
                    found = True
            if found == False:
                print("No manager records found.")

        elif choice == "4":
            found = False
            for employee in self.employees:
                if isinstance(employee, Developer):
                    employee.display()
                    found = True
            if found == False:
                print("No developer records found.")

        elif choice == "5":
            if len(self.employees) == 0:
                print("No employee records found.")
            else:
                for employee in self.employees:
                    employee.display()

        else:
            print("Invalid choice.")

    def update_salary(self):
        print("\n--- Update Employee Salary ---")
        employee_id = input("Enter Employee ID: ")

        for employee in self.employees:
            if employee.get_employee_id() == employee_id:
                print("Current Salary: $", employee.get_salary(), sep="")
                new_salary = float(input("Enter New Salary: "))
                employee.set_salary(new_salary)
                print("Salary updated successfully.")
                return

        print("Employee not found.")

    def remove_employee(self):
        print("\n--- Remove Employee ---")
        employee_id = input("Enter Employee ID: ")

        for employee in self.employees:
            if employee.get_employee_id() == employee_id:
                self.employees.remove(employee)
                print("Employee removed successfully.")
                return

        print("Employee not found.")

    def run(self):
        print("--- Python OOP Project: Employee Management System ---")
        # print("Is Manager a subclass of Employee?", issubclass(Manager, Employee))
        # print("Is Developer a subclass of Employee?", issubclass(Developer, Employee))

        while True:
            print("\nChoose an operation:")
            print("1. Create a Person")
            print("2. Create an Employee")
            print("3. Create a Manager")
            print("4. Create a Developer")
            print("5. Show Details")
            print("6. Update Employee Salary")
            print("7. Remove Employee")
            print("8. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.create_person()
            elif choice == "2":
                self.create_employee()
            elif choice == "3":
                self.create_manager()
            elif choice == "4":
                self.create_developer()
            elif choice == "5":
                self.show_details()
            elif choice == "6":
                self.update_salary()
            elif choice == "7":
                self.remove_employee()
            elif choice == "8":
                print("\nExiting the system. Goodbye!")
                break
            else:
                print("Invalid choice. Please select from 1 to 8.")


system = EmployeeManagementSystem()
system.run()
