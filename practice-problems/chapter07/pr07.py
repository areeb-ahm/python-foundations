"""
Write a program to print the following star pattern.
*
***
***** for n = 3
"""

n = int(input("Enter n: "))

x = 1
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * x)
    x += 2