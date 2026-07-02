"""
A spam comment is defined as a text containing following keywords:
“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
to detect these spams.
"""

spam = ["make a lot of money", "buy now", "subscribe this", "click this"]

comment = input("Enter your comment: ").lower()

for item in spam:
    if item in comment:
        print("It's a spam.")
        break
else:
    print("Not a spam.")