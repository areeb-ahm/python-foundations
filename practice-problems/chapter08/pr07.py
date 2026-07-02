"""
Write a python function to remove a given word from a list ad strip it at the same
time.
"""

def remove(list, word):
    # word.strip()
    return [item.strip() for item in list if item.strip() != word]


fruits = ["  apple  ", "banana", "  banana  ", "cherry", "  date  "]

cleanList = remove(fruits, "banana")

print(cleanList)