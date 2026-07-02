"""
Write a recursive function to calculate the sum of first n natural numbers.
"""

def sumN(num):
    if num == 0:
        return 0
    
    return num + sumN(num - 1)

sum = sumN(4)
print(sum)