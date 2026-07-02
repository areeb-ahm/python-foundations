"""
Write a program to find out whether a student has passed or failed if it requires a
total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
take marks as an input from the user.
"""

total = int(input("Enter total marks: "))

marks1 = ((int(input("Enter marks: ")) / total) * 100)
marks2 = ((int(input("Enter marks: ")) / total) * 100)
marks3 = ((int(input("Enter marks: ")) / total) * 100)

percentage = ((marks1 + marks2 + marks3) / 3) * 100

if marks1 < 33 or marks2 < 33 or marks3 < 33 or percentage < 33:
    print("Failed!")
else:
    print("Passed!")