# Employee Management System

A menu-driven **Python OOP Employee Management System** built to
demonstrate object-oriented programming concepts such as inheritance,
encapsulation, method overriding, and polymorphism.

## Project Overview

The application allows users to create and manage people and employees
from the terminal. Employees can be created as regular employees,
managers, or developers. The system stores records while the program is
running and provides options to display details, update salaries, and
remove employees.

## Features

-   Create a person with a name and age.
-   Create an employee with an employee ID and salary.
-   Create a manager with an additional department field.
-   Create a developer with an additional programming-language field.
-   Display person, employee, manager, developer, or all employee
    records.
-   Update an employee's salary using their employee ID.
-   Remove an employee using their employee ID.
-   Check employee IDs to prevent duplicate IDs.
-   Run the application through a simple interactive command-line menu.

## Object-Oriented Programming Concepts

### 1. Inheritance

`Employee` inherits from `Person`. `Manager` and `Developer` both
inherit from `Employee`.

``` text
Person
  └── Employee
        ├── Manager
        └── Developer
```

### 2. Encapsulation

The `Employee` class stores the employee ID and salary in private-style
attributes:

-   `__employee_id`
-   `__salary`

These values are accessed and changed through getter and setter methods.

### 3. Method Overriding

The `display()` method is defined in `Person` and overridden in
`Employee`, `Manager`, and `Developer` to display the relevant
information for each class.

### 4. Polymorphism

The management system can call `display()` on different employee
objects. Each object uses the implementation appropriate to its class.

### 5. Constructor Reuse

The `super()` function calls the parent class constructor and display
method, avoiding unnecessary duplication.

## Project Structure

``` text
project/
└── main.py
└── output.jpg
```

The project can be run from a single Python file.

## Requirements

-   Python 3.8 or later
-   No third-party packages are required.

## How to Run

1.  Save the project code in a file named `main.py`.
2.  Open Terminal or a command prompt.
3.  Navigate to the folder containing `main.py`.
4.  Run:

``` bash
python3 main.py
```

On some systems, you can use:

``` bash
python main.py
```

## Menu Options

When the program starts, the following menu is displayed:

    Option Operation
  -------- ------------------------
         1 Create a Person
         2 Create an Employee
         3 Create a Manager
         4 Create a Developer
         5 Show Details
         6 Update Employee Salary
         7 Remove Employee
         8 Exit

The **Show Details** option opens a submenu:

    Option Details
  -------- ---------------
         1 Person
         2 Employee
         3 Manager
         4 Developer
         5 All Employees

## Example Usage

For example, to create a developer:

1.  Select option `4` from the main menu.
2.  Enter the developer's name and age.
3.  Enter a unique employee ID.
4.  Enter the salary.
5.  Enter the programming language.

To update a salary, select option `6`, enter the employee ID, and then
enter the new salary.

## Program Output

The following screenshot shows an example run of the Employee Management
System, including record creation, displaying developer details,
updating a salary, and exiting the program.

![Employee Management System terminal output](output.webp)

> Keep `output.webp` in the same folder as this `README.md` file so the
> image displays correctly on GitHub or another Markdown viewer.

## Notes

-   Records are stored in memory and are not saved to a database or
    file. They are cleared when the program exits.
-   Employee IDs are checked for duplicates among the employee records
    created during the current run.
-   Salary and age inputs are expected to be numeric.
-   The application is a learning project demonstrating Python OOP
    fundamentals.

## Author

Add your name here.
