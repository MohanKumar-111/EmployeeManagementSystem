import csv
import json


class Person:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class Employee(Person):
    def __init__(self, id, name, salary):
        super().__init__(id, name)
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class Manager(Employee):
    def __init__(self, id, name, salary, bonus):
        super().__init__(id, name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


class FileHandler:

    def read_csv(self, filename):
        employees = []

        try:
            with open(filename, "r") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    employees.append(row)

        except Exception as e:
            print("CSV Error:", e)

        return employees

    def read_json(self, filename):
        try:
            with open(filename, "r") as file:
                return json.load(file)

        except Exception as e:
            print("JSON Error:", e)
            return {}


class ReportGenerator:

    def generate_summary(self, employee):

        salary = employee.calculate_salary()

        if salary > 50000:
            status = "High Income"
        else:
            status = "Normal"

        return f"{employee.id} | {employee.name} | Salary: {salary} | {status}"

    def save_output(self, report):

        with open("report.txt", "w") as file:
            for line in report:
                file.write(line + "\n")


fh = FileHandler()

employees = fh.read_csv("employee.csv")
bonus = fh.read_json("bonus.json")

rg = ReportGenerator()

report = []

for emp in employees:

    emp_id = emp["id"]
    name = emp["name"]
    salary = float(emp["salary"])

    if emp_id in bonus:
        obj = Manager(emp_id, name, salary, bonus[emp_id])
    else:
        obj = Employee(emp_id, name, salary)

    report.append(rg.generate_summary(obj))

rg.save_output(report)

for line in report:
    print(line)
