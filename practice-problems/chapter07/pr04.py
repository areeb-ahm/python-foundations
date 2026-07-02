"""
Write a program to find whether a given number is prime or not.
"""

num = int(input("Enter number: "))

if num <= 1:
    print("Not a prime")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Number is not a prime")
            break
    else:
        print("Number is a prime")