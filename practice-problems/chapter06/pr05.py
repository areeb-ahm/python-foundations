"""
Write a program which finds out whether a given name is present in a list or not.
"""

names = ["Alice", "Bob", "Charlie", "Diana"]

name = input("Enter your name: ")

if name in names:
    print("Present")
else:
    print("Not present")