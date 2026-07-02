class Employee:
    def __init__(self, salary, increment):
        self.salary = salary
        self.increment = increment

    @property
    def salaryAfterIncrement(self):
        return self.salary + self.increment

    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, new_total_salary):
        self.increment = new_total_salary - self.salary

emp = Employee(50000, 5000)

print("--- Initial State ---")
print(f"Base Salary: {emp.salary}")
print(f"Current Increment: {emp.increment}")
print(f"Total Salary (via Getter): {emp.salaryAfterIncrement}") # Output: 55000

print("\n--- Triggering the Setter ---")
# We change the total salary directly. Python automatically routes this value to the setter!
emp.salaryAfterIncrement = 58000 

print(f"Base Salary (remains unchanged): {emp.salary}")
print(f"Automatically Updated Increment: {emp.increment}")