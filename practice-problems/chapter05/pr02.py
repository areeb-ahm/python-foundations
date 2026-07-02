"""
Write a program to input eight numbers from the user and display all the unique
numbers (once).
"""

mySet = set()

num1 = int(input("Enter number: "))
num2 = int(input("Enter number: "))
num3 = int(input("Enter number: "))
num4 = int(input("Enter number: "))
num5 = int(input("Enter number: "))
num6 = int(input("Enter number: "))
num7 = int(input("Enter number: "))
num8 = int(input("Enter number: "))

mySet.add(num1)
mySet.add(num2)
mySet.add(num3)
mySet.add(num4)
mySet.add(num5)
mySet.add(num6)
mySet.add(num7)
mySet.add(num8)

print(mySet)