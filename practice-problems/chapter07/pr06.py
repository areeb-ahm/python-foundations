"""
Write a program to calculate the factorial of a given number using for loop.
"""

num = int(input("Enter number to calculate factorial: "))

factorial = 1
for i in range(num, 0, -1):
    factorial *= i

print("Factorial:", factorial)