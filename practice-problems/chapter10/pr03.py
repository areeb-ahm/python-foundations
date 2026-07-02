"""
Create a class with a class attribute a; create an object from it and set ‘a’
directly using ‘object.a = 0’. Does this change the class attribute?
"""

class MyClass:
    a = 10

num = MyClass
num.a = 12

print(num.a)