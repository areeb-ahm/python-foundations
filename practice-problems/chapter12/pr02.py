"""
Write a program to print third, fifth and seventh element from a list using enumerate
function.
"""

list = [2, 5, 1, 5, 4, 9, 4, 8]

for index, item in enumerate(list):
    if index == 2 or index == 4 or index == 6:
        print(item)