"""
Store the multiplication tables generated in problem 3 in a file named Tables.txt.
"""

num = int(input("Enter number: "))

list = [num * i for i in range(1, 11)]

# print(list)

with open("tables.txt", "a") as f:
    f.write(f"Table of {num}: {list}\n")