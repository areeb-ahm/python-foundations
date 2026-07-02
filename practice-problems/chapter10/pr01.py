"""
Create a class “Programmer” for storing information of few programmers
working at Microsoft.
"""

class Programmer:
    def __init__(self, name, salary, dept):
        self.name = name
        self.salary = salary
        self.dept = dept

prog1 = Programmer("David", 12000, "Tech")

print("Name:", prog1.name)
print("Salary:", prog1.salary)
print("Department:", prog1.dept)