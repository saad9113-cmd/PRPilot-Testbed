import json
import os

def calculate_bonus(salary, performance):
    if performance == "Excellent":
        bonus = salary * 0.20
    elif performance == "Good":
        bonus = salary * 0.15
    elif performance == "Average":
        bonus = salary * 0.10
    else:
        bonus = salary * 0.05

    return bonus


def calculate_net_salary(salary, bonus, tax_rate):
    tax = salary * tax_rate
    net_salary = salary + bonus - tax
    return net_salary


def get_employee_details():
    name = input("Enter employee name: ")
    salary = input("Enter monthly salary: ")
    performance = input("Enter performance: ")

    return name, salary, performance


def main():
    employees = []

    for i in range(3):
        name, salary, performance = get_employee_details()

        bonus = calculate_bonus(salary, performance)
        net_salary = calculate_net_salary(salary, bonus, 0.10)

        employee = {
            "name": name,
            "salary": salary,
            "bonus": bonus,
            "net_salary": net_salary
        }

        employees.append(employee)

    with open("employee_data.json", "w") as file:
        json.dump(employees, file, indent=4)

    print("\nEmployee Salary Report")

    for employee in employees:
        print(f"Name: {employee['name']}")
        print(f"Net Salary: {employee['net_salary']:.2f}")


if __name__ == "__main__":
    main()
