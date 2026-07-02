"""
Write a class “Calculator” capable of finding square, cube and square root of a
number.
"""

class Calculator:
    def __init__(self, num):
        self.num = num

    def sqaure(self):
        return self.num * self.num
    
    def cube(self):
        return self.num * self.num * self.num
    
    def sqrRoot(self):
        return self.num ** 0.5
    
cal1 = Calculator(4)

print(cal1.cube())
print(cal1.sqaure())
print(cal1.sqrRoot())