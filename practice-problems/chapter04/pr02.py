"""
Write a program to accept marks of 6 students and display them in a sorted
manner.
"""

st1 = int(input("Enter marks: "))
st2 = int(input("Enter marks: "))
st3 = int(input("Enter marks: "))
st4 = int(input("Enter marks: "))
st5 = int(input("Enter marks: "))
st6 = int(input("Enter marks: "))

marks = []

marks.append(st1)
marks.append(st2)
marks.append(st3)
marks.append(st4)
marks.append(st5)
marks.append(st6)

marks.sort()

print(marks)