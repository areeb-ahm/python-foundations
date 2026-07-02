"""
Write a program to print multiplication table of n using for loops in reversed
order.
"""

num = int(input("Enter number: "))

for i in range(10, 0, -1):
    print(f"{num} X {11 - i} = {num * (11 - i)}")